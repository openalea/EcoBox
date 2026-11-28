# EcoBox, the C++ codec of EcoBox: a library (ecobox::ecobox), its tests, the conformance tool, and, when
# CPlantBox is given (ECOBOX_CPLANTBOX_SOURCE_DIR and ECOBOX_CPLANTBOX_LIBRARY), CPlantBox's adapter.
#
#   cmake -S bindings/cpp -B build && cmake --build build && ctest --test-dir build
#
# Licence: GPL-3.0 (LICENSE), as CPlantBox; the rest of EcoBox is CeCILL-C.
cmake_minimum_required(VERSION 3.16)
project(ecobox VERSION 0.1.0 LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

option(ECOBOX_BUILD_TESTS "Build the tests and the conformance tool" ${PROJECT_IS_TOP_LEVEL})
set(ECOBOX_CPLANTBOX_SOURCE_DIR "" CACHE PATH "CPlantBox's source folder (its src/ holds structural/), for the adapter")
set(ECOBOX_CPLANTBOX_LIBRARY "" CACHE FILEPATH "CPlantBox's built library (libCPlantBox), for the adapter")

# The dependencies: nlohmann_json (header-only) and minizip-ng (ZIP64 archives, deflate with zlib, lzma with liblzma),
# each found installed or fetched
find_package(nlohmann_json 3.11 QUIET)
if(NOT nlohmann_json_FOUND)
    include(FetchContent)
    FetchContent_Declare(nlohmann_json
        URL https://github.com/nlohmann/json/releases/download/v3.12.0/json.tar.xz
        URL_HASH SHA256=42f6e95cad6ec532fd372391373363b62a14af6d771056dbfc86160e6dfff7aa)
    set(JSON_Install ON CACHE BOOL "" FORCE)
    FetchContent_MakeAvailable(nlohmann_json)
endif()

# minizip-ng: installed as its own package (MINIZIP::minizip-ng), or with its compatibility layer (MINIZIP::minizip,
# conda-forge's "minizip"); else fetched and built static with deflate and lzma only (zlib and liblzma found, or fetched
# by it). An installed EcoBox needs an installed minizip-ng; a fetched one is for building in the tree.
set(ECOBOX_MINIZIP_PACKAGE "")
find_package(minizip-ng 4 CONFIG QUIET)
if(TARGET MINIZIP::minizip-ng)
    set(ECOBOX_MINIZIP_PACKAGE minizip-ng)
    set(ECOBOX_MINIZIP MINIZIP::minizip-ng)
else()
    find_package(minizip 4 CONFIG QUIET)
    if(TARGET MINIZIP::minizip)
        set(ECOBOX_MINIZIP_PACKAGE minizip)
        set(ECOBOX_MINIZIP MINIZIP::minizip)
    endif()
endif()
if(NOT ECOBOX_MINIZIP_PACKAGE)
    include(FetchContent)
    FetchContent_Declare(minizip_ng
        URL https://github.com/zlib-ng/minizip-ng/archive/refs/tags/4.0.10.tar.gz
        URL_HASH SHA256=c362e35ee973fa7be58cc5e38a4a6c23cc8f7e652555daf4f115a9eb2d3a6be7)
    foreach(option MZ_COMPAT MZ_BZIP2 MZ_ZSTD MZ_LIBCOMP MZ_PKCRYPT MZ_WZAES MZ_OPENSSL MZ_LIBBSD MZ_ICONV)
        set(${option} OFF CACHE BOOL "" FORCE)
    endforeach()
    foreach(option MZ_ZLIB MZ_LZMA MZ_FETCH_LIBS)
        set(${option} ON CACHE BOOL "" FORCE)
    endforeach()
    set(SKIP_INSTALL_ALL ON)
    set(ECOBOX_SHARED_LIBS ${BUILD_SHARED_LIBS})
    set(BUILD_SHARED_LIBS OFF)
    FetchContent_MakeAvailable(minizip_ng)
    set(BUILD_SHARED_LIBS ${ECOBOX_SHARED_LIBS})
    set_target_properties(minizip-ng PROPERTIES POSITION_INDEPENDENT_CODE ON)
    set(ECOBOX_MINIZIP $<BUILD_INTERFACE:MINIZIP::minizip-ng>)
endif()
if(ECOBOX_MINIZIP_PACKAGE)
    message(STATUS "ecobox: archives with the installed minizip-ng (package ${ECOBOX_MINIZIP_PACKAGE})")
else()
    message(STATUS "ecobox: archives with minizip-ng, fetched")
endif()

add_library(ecobox
    src/model.cpp
    src/glb.cpp
    src/codec.cpp
    src/sequence.cpp
    src/dump.cpp
    src/parts.cpp
    src/archive.cpp
    src/coupling.cpp)
add_library(ecobox::ecobox ALIAS ecobox)
target_include_directories(ecobox PUBLIC
    $<BUILD_INTERFACE:${CMAKE_CURRENT_SOURCE_DIR}/include>
    $<INSTALL_INTERFACE:include>)
target_link_libraries(ecobox PUBLIC nlohmann_json::nlohmann_json)
target_link_libraries(ecobox PRIVATE ${ECOBOX_MINIZIP})

# The coupling's ZeroMQ transport, with libzmq when found (its folder transport needs nothing)
option(ECOBOX_WITH_ZMQ "Build the coupling's ZeroMQ transport (libzmq)" ON)
if(ECOBOX_WITH_ZMQ)
    find_path(ZMQ_INCLUDE_DIR zmq.h)
    find_library(ZMQ_LIBRARY NAMES zmq libzmq)
    if(ZMQ_INCLUDE_DIR AND ZMQ_LIBRARY)
        target_include_directories(ecobox PRIVATE ${ZMQ_INCLUDE_DIR})
        target_link_libraries(ecobox PRIVATE ${ZMQ_LIBRARY})
        target_compile_definitions(ecobox PRIVATE ECOBOX_WITH_ZMQ)
        message(STATUS "ecobox: the coupling's ZeroMQ transport, with ${ZMQ_LIBRARY}")
    else()
        message(STATUS "ecobox: libzmq not found, the coupling's folder transport only")
    endif()
endif()
target_compile_features(ecobox PUBLIC cxx_std_17)
set_target_properties(ecobox PROPERTIES POSITION_INDEPENDENT_CODE ON)
if(MSVC)
    target_compile_options(ecobox PRIVATE /W4 /bigobj)
else()
    target_compile_options(ecobox PRIVATE -Wall -Wextra -Wpedantic)
endif()

# Installed as a CMake package: find_package(ecobox) then target_link_libraries(... ecobox::ecobox)
include(GNUInstallDirs)
include(CMakePackageConfigHelpers)
install(TARGETS ecobox EXPORT ecoboxTargets
    ARCHIVE DESTINATION ${CMAKE_INSTALL_LIBDIR}
    LIBRARY DESTINATION ${CMAKE_INSTALL_LIBDIR}
    RUNTIME DESTINATION ${CMAKE_INSTALL_BINDIR})
install(DIRECTORY include/ DESTINATION ${CMAKE_INSTALL_INCLUDEDIR})
install(FILES LICENSE DESTINATION ${CMAKE_INSTALL_DATADIR}/ecobox)
install(EXPORT ecoboxTargets NAMESPACE ecobox:: DESTINATION ${CMAKE_INSTALL_LIBDIR}/cmake/ecobox)
configure_package_config_file(cmake/ecoboxConfig.cmake.in ${CMAKE_CURRENT_BINARY_DIR}/ecoboxConfig.cmake
    INSTALL_DESTINATION ${CMAKE_INSTALL_LIBDIR}/cmake/ecobox)
write_basic_package_version_file(${CMAKE_CURRENT_BINARY_DIR}/ecoboxConfigVersion.cmake
    COMPATIBILITY SameMinorVersion)
install(FILES ${CMAKE_CURRENT_BINARY_DIR}/ecoboxConfig.cmake ${CMAKE_CURRENT_BINARY_DIR}/ecoboxConfigVersion.cmake
    DESTINATION ${CMAKE_INSTALL_LIBDIR}/cmake/ecobox)

if(ECOBOX_BUILD_TESTS)
    enable_testing()
    set(ECOBOX_CONFORMANCE "${CMAKE_CURRENT_SOURCE_DIR}/../../conformance")
    add_executable(ecobox_conformance_run tools/conformance_run.cpp)
    target_link_libraries(ecobox_conformance_run PRIVATE ecobox::ecobox)
    add_executable(ecobox_coupling_conformance tools/coupling_conformance.cpp)
    target_link_libraries(ecobox_coupling_conformance PRIVATE ecobox::ecobox)
    add_executable(ecobox_tests test/test_ecobox.cpp)
    target_link_libraries(ecobox_tests PRIVATE ecobox::ecobox)
    add_test(NAME ecobox_tests COMMAND ecobox_tests "${ECOBOX_CONFORMANCE}")
endif()

# CPlantBox's adapter: built when CPlantBox's sources and library are given
if(ECOBOX_CPLANTBOX_SOURCE_DIR AND ECOBOX_CPLANTBOX_LIBRARY)
    add_subdirectory(cplantbox)
endif()

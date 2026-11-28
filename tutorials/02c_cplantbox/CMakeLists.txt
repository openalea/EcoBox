# Tutorial 2c: CPlantBox writes and reads EcoBox. Built on CPlantBox's sources and library (README.md):
#
#   cmake -S . -B build -DCPLANTBOX_SOURCE_DIR=/path/to/CPlantBox -DCPLANTBOX_LIBRARY=/path/to/libCPlantBox.a
#   cmake --build build && ./build/cplantbox_tutorial /path/to/CPlantBox/modelparameter/structural outputs
cmake_minimum_required(VERSION 3.16)
project(ecobox_tutorial_cplantbox LANGUAGES CXX)

set(CPLANTBOX_SOURCE_DIR "" CACHE PATH "CPlantBox's source folder")
set(CPLANTBOX_LIBRARY "" CACHE FILEPATH "CPlantBox's built library (libCPlantBox.a)")
if(NOT CPLANTBOX_SOURCE_DIR OR NOT CPLANTBOX_LIBRARY)
    message(FATAL_ERROR "give CPlantBox: -DCPLANTBOX_SOURCE_DIR=... -DCPLANTBOX_LIBRARY=... (README.md)")
endif()

# EcoBox's C++ codec and CPlantBox's adapter, from this repository
set(ECOBOX_CPLANTBOX_SOURCE_DIR "${CPLANTBOX_SOURCE_DIR}" CACHE PATH "" FORCE)
set(ECOBOX_CPLANTBOX_LIBRARY "${CPLANTBOX_LIBRARY}" CACHE FILEPATH "" FORCE)
set(ECOBOX_BUILD_TESTS OFF CACHE BOOL "" FORCE)
add_subdirectory(../../bindings/cpp ecobox)

add_executable(cplantbox_tutorial cplantbox_tutorial.cpp)
target_link_libraries(cplantbox_tutorial PRIVATE ecobox::cplantbox)

# CPlantBox's adapter (ecobox::cplantbox), on CPlantBox's built library and its sources' headers:
#
#   cmake -S bindings/cpp -B build -DECOBOX_CPLANTBOX_SOURCE_DIR=/path/to/CPlantBox \
#         -DECOBOX_CPLANTBOX_LIBRARY=/path/to/build/src/libCPlantBox.a
#
# Status: a first proposal for CPlantBox's team, not a part of EcoBox (whose requirements and CI do not depend on it),
# built and tested by hand (README.md here); it moves into CPlantBox once its team adopts it.
set(CPLANTBOX_SOURCE "${ECOBOX_CPLANTBOX_SOURCE_DIR}/src")
add_library(CPlantBox::CPlantBox UNKNOWN IMPORTED)
set_target_properties(CPlantBox::CPlantBox PROPERTIES
    IMPORTED_LOCATION "${ECOBOX_CPLANTBOX_LIBRARY}"
    INTERFACE_INCLUDE_DIRECTORIES "${CPLANTBOX_SOURCE}/structural;${CPLANTBOX_SOURCE}/functional;${CPLANTBOX_SOURCE}/visualisation;${CPLANTBOX_SOURCE}/external/tinyxml2;${CPLANTBOX_SOURCE}/external/eigen")

add_library(ecobox_cplantbox src/cplantbox.cpp)
add_library(ecobox::cplantbox ALIAS ecobox_cplantbox)
target_include_directories(ecobox_cplantbox PUBLIC $<BUILD_INTERFACE:${CMAKE_CURRENT_SOURCE_DIR}/include>)
target_link_libraries(ecobox_cplantbox PUBLIC ecobox::ecobox CPlantBox::CPlantBox)
if(MSVC)
    target_compile_definitions(ecobox_cplantbox PRIVATE _USE_MATH_DEFINES NOMINMAX)
endif()

if(ECOBOX_BUILD_TESTS)
    add_executable(ecobox_cplantbox_tests test/test_cplantbox.cpp)
    target_link_libraries(ecobox_cplantbox_tests PRIVATE ecobox::cplantbox)
    add_test(NAME ecobox_cplantbox_tests
             COMMAND ecobox_cplantbox_tests "${ECOBOX_CONFORMANCE}" "${ECOBOX_CPLANTBOX_SOURCE_DIR}/modelparameter/structural"
                     "${CMAKE_CURRENT_BINARY_DIR}/cplantbox_out")
endif()

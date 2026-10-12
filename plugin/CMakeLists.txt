# Gap Tool for Adobe Illustrator - CMake build
#
# Requires the Adobe Illustrator SDK (free download from the Adobe Developer
# site). Point ILLUSTRATOR_SDK at its root, e.g.
#
#   cmake -S plugin -B build -DILLUSTRATOR_SDK=/path/to/illustrator_sdk -G Xcode
#   cmake --build build --config Release
#
# The geometry tests need no SDK:
#
#   cmake -S plugin -B build-tests -DGAPTOOL_BUILD_PLUGIN=OFF
#   cmake --build build-tests && ctest --test-dir build-tests
#
# See BUILDING.md for the full walk-through, including the alternative of
# dropping these sources into the SDK's Tutorial sample project.

cmake_minimum_required(VERSION 3.20)
project(GapTool LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

option(GAPTOOL_BUILD_PLUGIN "Build the Illustrator plug-in (needs ILLUSTRATOR_SDK)" ON)
option(GAPTOOL_BUILD_TESTS  "Build the SDK-free geometry tests" ON)
set(ILLUSTRATOR_SDK "$ENV{ILLUSTRATOR_SDK}" CACHE PATH "Root of the Adobe Illustrator SDK")

# ---------------------------------------------------------------- tests
if(GAPTOOL_BUILD_TESTS)
    enable_testing()
    add_executable(gap_geometry_tests tests/GapGeometryTests.cpp)
    target_include_directories(gap_geometry_tests PRIVATE Source)
    add_test(NAME gap_geometry COMMAND gap_geometry_tests)
endif()

# --------------------------------------------------------------- plug-in
if(GAPTOOL_BUILD_PLUGIN)
    if(NOT ILLUSTRATOR_SDK OR NOT EXISTS "${ILLUSTRATOR_SDK}/illustratorapi")
        message(FATAL_ERROR "ILLUSTRATOR_SDK must point at the Illustrator SDK root (containing illustratorapi/ and samplecode/). Pass -DGAPTOOL_BUILD_PLUGIN=OFF to build only the tests.")
    endif()

    set(SDK_COMMON "${ILLUSTRATOR_SDK}/samplecode/common")
    set(SDK_API    "${ILLUSTRATOR_SDK}/illustratorapi")

    set(GAPTOOL_SOURCES
        Source/GapToolPlugin.cpp
        Source/GapToolSuites.cpp
        # the SDK's shared plug-in framework (PluginMain, message dispatch, suite handling)
        ${SDK_COMMON}/source/Main.cpp
        ${SDK_COMMON}/source/Plugin.cpp
        ${SDK_COMMON}/source/Suites.cpp
        ${SDK_COMMON}/source/AppContext.cpp
        ${SDK_COMMON}/source/IAIUnicodeString.cpp
        ${SDK_COMMON}/source/IAIFilePath.cpp
    )

    add_library(GapTool MODULE ${GAPTOOL_SOURCES})

    target_include_directories(GapTool PRIVATE
        Source
        ${SDK_COMMON}/includes
        ${SDK_API}/ai
        ${SDK_API}/pica_sp
        ${SDK_API}/ate
        ${SDK_API}/illustrator
        ${SDK_API}/illustrator/actions
    )

    if(APPLE)
        # Illustrator plug-ins are bundles with the .aip extension and a Rez'd PiPL.
        set_target_properties(GapTool PROPERTIES
            BUNDLE TRUE
            BUNDLE_EXTENSION "aip"
            MACOSX_BUNDLE_INFO_PLIST "${CMAKE_CURRENT_SOURCE_DIR}/Resources/mac/Info.plist"
            OUTPUT_NAME "GapTool"
        )
        target_compile_definitions(GapTool PRIVATE MAC_ENV=1)
        target_link_libraries(GapTool PRIVATE "-framework Carbon" "-framework Cocoa")

        # Compile the PiPL with Rez and copy icons / cursors into Contents/Resources.
        set(RSRC_OUT "${CMAKE_CURRENT_BINARY_DIR}/GapTool.rsrc")
        add_custom_command(
            OUTPUT "${RSRC_OUT}"
            COMMAND Rez -o "${RSRC_OUT}" -useDF -i "${SDK_API}/ai" -i "${SDK_API}/pica_sp" "${CMAKE_CURRENT_SOURCE_DIR}/Resources/mac/GapTool.r"
            DEPENDS "${CMAKE_CURRENT_SOURCE_DIR}/Resources/mac/GapTool.r"
            COMMENT "Rez PiPL")
        add_custom_target(GapToolPiPL DEPENDS "${RSRC_OUT}")
        add_dependencies(GapTool GapToolPiPL)
        add_custom_command(TARGET GapTool POST_BUILD
            COMMAND ${CMAKE_COMMAND} -E make_directory "$<TARGET_BUNDLE_CONTENT_DIR:GapTool>/Resources"
            COMMAND ${CMAKE_COMMAND} -E copy "${RSRC_OUT}" "$<TARGET_BUNDLE_CONTENT_DIR:GapTool>/Resources/GapTool.rsrc"
            COMMAND ${CMAKE_COMMAND} -E copy "${CMAKE_CURRENT_SOURCE_DIR}/Resources/icons/GapTool.svg"     "$<TARGET_BUNDLE_CONTENT_DIR:GapTool>/Resources/19101.svg"
            COMMAND ${CMAKE_COMMAND} -E copy "${CMAKE_CURRENT_SOURCE_DIR}/Resources/icons/GapToolDark.svg" "$<TARGET_BUNDLE_CONTENT_DIR:GapTool>/Resources/19102.svg"
            COMMAND ${CMAKE_COMMAND} -E copy "${CMAKE_CURRENT_SOURCE_DIR}/Resources/cursors/19111.png"      "$<TARGET_BUNDLE_CONTENT_DIR:GapTool>/Resources/19111.png"
            COMMAND ${CMAKE_COMMAND} -E copy "${CMAKE_CURRENT_SOURCE_DIR}/Resources/cursors/19112.png"      "$<TARGET_BUNDLE_CONTENT_DIR:GapTool>/Resources/19112.png"
            COMMENT "Packaging PiPL, icons and cursors into GapTool.aip")
    elseif(WIN32)
        target_sources(GapTool PRIVATE Resources/win/GapTool.rc)
        target_include_directories(GapTool PRIVATE Resources/win)
        set_target_properties(GapTool PROPERTIES SUFFIX ".aip" OUTPUT_NAME "GapTool")
        target_compile_definitions(GapTool PRIVATE WIN_ENV=1 _CRT_SECURE_NO_WARNINGS)
    endif()
endif()

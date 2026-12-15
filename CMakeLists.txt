cmake_minimum_required(VERSION 3.15)
# Keep native and Python releases on the same version, including standalone builds.
set_property(DIRECTORY APPEND PROPERTY CMAKE_CONFIGURE_DEPENDS "${CMAKE_CURRENT_SOURCE_DIR}/pyproject.toml")
file(STRINGS "${CMAKE_CURRENT_SOURCE_DIR}/pyproject.toml" version_line REGEX "^version = " LIMIT_COUNT 1)
string(REGEX MATCH "[0-9]+[.][0-9]+[.][0-9]+" bspmap_version "${version_line}")
project(bspmap VERSION ${bspmap_version} LANGUAGES CXX)
include(GNUInstallDirs)

# Set C++ standard
set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

# Export compile commands for IDE support
set(CMAKE_EXPORT_COMPILE_COMMANDS ON)

# Find OpenMP
if(SKBUILD AND MSVC)
    # A ctypes wheel should not require a separate Visual C++ OpenMP runtime.
    set(CMAKE_MSVC_RUNTIME_LIBRARY "MultiThreaded$<$<CONFIG:Debug>:Debug>")
else()
    find_package(OpenMP)
endif()

# Optimization flags for Release build
if(MSVC)
    # MSVC: treat all source files as UTF-8 to handle Chinese comments
    add_compile_options(/utf-8)
    # MSVC: /O2 (默认) 或 /Ox (最大速度优化)
    add_compile_options($<$<CONFIG:Release>:/O2>)
    # 可选：启用内联函数扩展
    add_compile_options($<$<CONFIG:Release>:/Ob2>)
    # 可选：启用全程序优化 (Link Time Optimization)
    set(CMAKE_INTERPROCEDURAL_OPTIMIZATION_RELEASE ON)
else()
    # GCC/Clang: -O3 (最大优化) 或 -Ofast (最激进优化，可能不符合标准)
    add_compile_options($<$<CONFIG:Release>:-O3>)
    # 可选：启用链接时优化
    set(CMAKE_INTERPROCEDURAL_OPTIMIZATION_RELEASE ON)
endif()

# Build options
option(BUILD_SHARED_LIBS "Build shared libraries" ON)
option(BUILD_TESTS "Build native tests" OFF)
if(BUILD_TESTS)
    enable_testing()
endif()

# Set output directories
set(CMAKE_ARCHIVE_OUTPUT_DIRECTORY ${CMAKE_BINARY_DIR}/lib)
set(CMAKE_LIBRARY_OUTPUT_DIRECTORY ${CMAKE_BINARY_DIR}/lib)
set(CMAKE_RUNTIME_OUTPUT_DIRECTORY ${CMAKE_BINARY_DIR}/bin)

# Platform-specific settings
# Note: CMAKE_WINDOWS_EXPORT_ALL_SYMBOLS disabled to avoid conflicts with LTO
# Use BSPMAP_API macro in headers instead

# Add subdirectories
add_subdirectory(src/cpp)

if(SKBUILD AND BSPMAP_EDITABLE)
    # Editable imports resolve capi.py in the source tree on every platform.
    set(package_bin "${CMAKE_CURRENT_SOURCE_DIR}/src/python/bspmap/bin")
    add_custom_target(bspmap_editable ALL
        COMMAND "${CMAKE_COMMAND}" -E make_directory "${package_bin}"
        COMMAND "${CMAKE_COMMAND}" -E copy_if_different "$<TARGET_FILE:bspmap>" "${package_bin}/"
        DEPENDS bspmap VERBATIM)
    return()
endif()

if(SKBUILD)
    install(TARGETS bspmap
        LIBRARY DESTINATION bspmap/bin
        RUNTIME DESTINATION bspmap/bin)
    return()
endif()

# Installation rules
install(TARGETS bspmap
    EXPORT bspmapTargets
    LIBRARY DESTINATION ${CMAKE_INSTALL_LIBDIR}
    ARCHIVE DESTINATION ${CMAKE_INSTALL_LIBDIR}
    RUNTIME DESTINATION ${CMAKE_INSTALL_BINDIR}
    INCLUDES DESTINATION ${CMAKE_INSTALL_INCLUDEDIR}
    PUBLIC_HEADER DESTINATION ${CMAKE_INSTALL_INCLUDEDIR}
)

# Install headers
install(DIRECTORY src/cpp/include/
    DESTINATION ${CMAKE_INSTALL_INCLUDEDIR}
)

# Export targets for CMake package
install(EXPORT bspmapTargets
    FILE bspmapTargets.cmake
    NAMESPACE bspmap::
    DESTINATION ${CMAKE_INSTALL_LIBDIR}/cmake/bspmap
)

# Create package config file
include(CMakePackageConfigHelpers)
configure_package_config_file(
    ${CMAKE_CURRENT_SOURCE_DIR}/cmake/bspmapConfig.cmake.in
    ${CMAKE_CURRENT_BINARY_DIR}/bspmapConfig.cmake
    INSTALL_DESTINATION ${CMAKE_INSTALL_LIBDIR}/cmake/bspmap
)

write_basic_package_version_file(
    ${CMAKE_CURRENT_BINARY_DIR}/bspmapConfigVersion.cmake
    VERSION ${PROJECT_VERSION}
    COMPATIBILITY SameMajorVersion
)

install(FILES
    ${CMAKE_CURRENT_BINARY_DIR}/bspmapConfig.cmake
    ${CMAKE_CURRENT_BINARY_DIR}/bspmapConfigVersion.cmake
    DESTINATION ${CMAKE_INSTALL_LIBDIR}/cmake/bspmap
)

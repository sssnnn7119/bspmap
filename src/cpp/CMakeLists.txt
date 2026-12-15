cmake_minimum_required(VERSION 3.15)

# Create the bspmap shared library
add_library(bspmap SHARED
    # 源文件
    bspmap.cpp      # 主文件，包含 C API 导出
    src/basisfunc.cpp   # B-spline 基函数
    src/tensor.cpp    # 多维数组实现
    src/mappingfunc.cpp  # 映射函数实现
    src/multidimfunc.cpp
    
    # 头文件（让 IDE 能显示和索引）
    ../../include/bspmap.h
    include/basisfunc.h
    include/tensor.h
    include/mappingfunc.h
    include/multidimfunc.h
)

# Add alias for consistent naming
add_library(bspmap::bspmap ALIAS bspmap)

if(NOT SKBUILD)
    set_target_properties(bspmap PROPERTIES
        VERSION ${PROJECT_VERSION}
        SOVERSION ${PROJECT_VERSION_MAJOR}
        PUBLIC_HEADER ${CMAKE_CURRENT_SOURCE_DIR}/../../include/bspmap.h
    )
endif()

# Include directories
target_include_directories(bspmap
    PUBLIC
        $<BUILD_INTERFACE:${CMAKE_CURRENT_SOURCE_DIR}/../../include>
        $<BUILD_INTERFACE:${CMAKE_CURRENT_SOURCE_DIR}/include>
        $<INSTALL_INTERFACE:include>
    PRIVATE
        ${CMAKE_CURRENT_SOURCE_DIR}/src
)

# Compile definitions
target_compile_definitions(bspmap
    PRIVATE
        BSPMAP_EXPORTS
        BSPMAP_VERSION="${PROJECT_VERSION}"
)

# Compiler warnings
if(MSVC)
    target_compile_options(bspmap PRIVATE /utf-8 /W4)
else()
    target_compile_options(bspmap PRIVATE -Wall -Wextra -Wpedantic)
endif()

# Link OpenMP if found
if(OpenMP_CXX_FOUND)
    target_link_libraries(bspmap PRIVATE OpenMP::OpenMP_CXX)
    message(STATUS "Linking bspmap with OpenMP")
endif()

if(NOT SKBUILD)
    add_executable(bspmap_demo demo.cpp)
    target_link_libraries(bspmap_demo PRIVATE bspmap::bspmap)
    install(TARGETS bspmap_demo RUNTIME DESTINATION ${CMAKE_INSTALL_BINDIR})
endif()

if(BUILD_TESTS)
    add_executable(bspmap_tests tests/test_basis.cpp)
    target_link_libraries(bspmap_tests PRIVATE bspmap::bspmap)
    add_test(NAME bspmap_native COMMAND bspmap_tests)
    set_tests_properties(bspmap_native PROPERTIES ENVIRONMENT "OMP_NUM_THREADS=2")
endif()

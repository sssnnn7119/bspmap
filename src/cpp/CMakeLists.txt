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

# Set library properties
set_target_properties(bspmap PROPERTIES
    VERSION ${PROJECT_VERSION}
    SOVERSION ${PROJECT_VERSION_MAJOR}
    OUTPUT_NAME "bspmap"
    PUBLIC_HEADER ${CMAKE_CURRENT_SOURCE_DIR}/../../include/bspmap.h
)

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
)

# Compiler warnings
if(MSVC)
    target_compile_options(bspmap PRIVATE /utf-8 /W4)
else()
    target_compile_options(bspmap PRIVATE -Wall -Wextra -Wpedantic)
endif()

# Link OpenMP if found
if(OpenMP_CXX_FOUND)
    target_link_libraries(bspmap PUBLIC OpenMP::OpenMP_CXX)
    message(STATUS "Linking bspmap with OpenMP")
endif()

# Link libraries (add any dependencies here)
# target_link_libraries(bspmap PUBLIC/PRIVATE dependency_name)
# ==================== Executable ====================
# Create the bspmap executable for testing/demo
add_executable(bspmap_demo
    tests/main.cpp
)

# Link the executable with the library
target_link_libraries(bspmap_demo PRIVATE bspmap::bspmap)

# Set output name
set_target_properties(bspmap_demo PROPERTIES
    OUTPUT_NAME "bspmap_demo"
)

# Install the executable
install(TARGETS bspmap_demo
    RUNTIME DESTINATION ${CMAKE_INSTALL_BINDIR}
)
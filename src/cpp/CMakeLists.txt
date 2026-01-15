cmake_minimum_required(VERSION 3.15)

# Create the bspmap shared library
add_library(bspmap SHARED
    # 源文件
    src/bspmapapi.cpp      # 主文件，包含 C API 导出
    src/basisfunc.cpp   # B-spline 基函数
    src/tensor.cpp    # 多维数组实现
    src/mappingfunc.cpp  # 映射函数实现
    
    # 头文件（让 IDE 能显示和索引）
    include/bspmapapi.h
    include/basisfunc.h
    include/tensor.h
    include/mappingfunc.h
)

# Add alias for consistent naming
add_library(bspmap::bspmap ALIAS bspmap)

# Set library properties
set_target_properties(bspmap PROPERTIES
    VERSION ${PROJECT_VERSION}
    SOVERSION ${PROJECT_VERSION_MAJOR}
    OUTPUT_NAME "bspmap"
    PUBLIC_HEADER include/bspmap/bspmap.h
)

# Include directories
target_include_directories(bspmap
    PUBLIC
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
    target_compile_options(bspmap PRIVATE /W4)
else()
    target_compile_options(bspmap PRIVATE -Wall -Wextra -Wpedantic)
endif()

# Link libraries (add any dependencies here)
# target_link_libraries(bspmap PUBLIC/PRIVATE dependency_name)



#pragma once

// Export/Import macros for Windows DLL
#ifdef _WIN32
    #ifdef BSPMAP_EXPORTS
        #define BSPMAP_API __declspec(dllexport)
    #else
        #define BSPMAP_API __declspec(dllimport)
    #endif
#else
    #define BSPMAP_API
#endif

// C++ API
namespace bspmap {

// B-spline library declarations
// TODO: Add your B-spline class declarations here

const char* get_version();

} // namespace bspmap

// C API for ctypes (no name mangling)
#ifdef __cplusplus
extern "C" {
#endif

BSPMAP_API const char* bspmap_get_version();

// ===== B-spline 基函数计算 =====
BSPMAP_API void bspmap_deboor_cox(
    const double* knot_vector,
    int knot_vector_size,
    int num_nodes, 
    int degree,
    double* result,      // 输出数组，由调用者分配
    int* result_size     // 输出：结果数组大小
);


#ifdef __cplusplus
}
#endif

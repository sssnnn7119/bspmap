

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

    // ===== B-spline basis function computation =====
    BSPMAP_API void bspmap_deboor_cox(
        const double* knot_vector,
        int knot_vector_size,
        int num_nodes,
        int degree,
        double* result
    );

    // ===== Basis derivative computation =====
    BSPMAP_API void bspmap_basis_derivative(
        double* basis_data,
        int dim1,
        int dim2,
        int dim3,
        double* result  // output array
    );

    // ===== Interval finding function =====
    BSPMAP_API void bspmap_find_interval(
        const double* knot_vector,
        int knot_vector_size,
        int degree,
        double* x,
        int size_x,
        int* interval_index  // output
    );

    // ===== Weight computation function =====
    BSPMAP_API void bspmap_compute_weight(
        const double* basis_data,
        int dim1,
        int dim2,
        int dim3,
        const double* knot_vector,
        int knot_vector_size,
        double* x,
        int size_x,
        double* weights,  // output array [ptidx, degree]
        int* interval_index  // output [ptidx]
    );
    

#ifdef __cplusplus
}
#endif

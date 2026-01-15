#include "bspmapapi.h"
#include "basisfunc.h"
#include <iostream>
#include "tensor.h"
#include "mappingfunc.h"
#include <span>
#include <vector>

namespace bspmap {

const char* get_version() {
    return "0.1.0";
}

// TODO: 这里添加主要的 C++ API 实现

} // namespace bspmap

// ==================== C API 导出 ====================
// 所有的 C API 集中在这里，方便 ctypes 调用
// 策略：C API 是薄包装层，内部调用 C++ 函数

extern "C" {

    // ===== 版本信息 =====
    BSPMAP_API const char* bspmap_get_version() {
        return bspmap::get_version();
    }

    // ===== B-spline basis function =====
    BSPMAP_API void bspmap_deboor_cox(
        const double* knot_vector,
        int knot_vector_size,
        int num_nodes,
        int degree,
        double* result  // output array
    ) {
        // call C++ function, using std::span to wrap pointers
        bspmap::Tensor basis = bspmap::deboor_cox(
            std::span<const double>(knot_vector, static_cast<size_t>(knot_vector_size)),
            num_nodes,
            degree
        );

        // copy results to output array
        const size_t size = basis.size();
        for (size_t i = 0; i < size; ++i) {
            result[i] = basis[i];
        }
    }

    // ===== interval finding function =====
    BSPMAP_API void bspmap_find_interval(
        const double* knot_vector,
        int knot_vector_size,
        int degree,
        double* x,
        int size_x,
        int* interval_index  // output
    ) {
        for (int i = 0; i < size_x; ++i) {
            int index = bspmap::find_interval(
                std::span<const double>(knot_vector, static_cast<size_t>(knot_vector_size)),
                degree,
                x[i]
            );
            interval_index[i] = index;
        }
    }

    // ===== weight computation =====
    BSPMAP_API void bspmap_compute_weight(
        const double* basis_data,
        int dim1,
        int dim2,
        int dim3,
        const double* knot_vector,
        int knot_vector_size,
        double* x,
        int size_x,
        double* weights  // output array [pt, degree]
    ) {

        // wrap basis_data into Tensor3D
        std::vector<int> shape = { dim1, dim2, dim3 };
        std::vector<double> basis_vector(basis_data, basis_data + (static_cast<size_t>(dim1) * static_cast<size_t>(dim2) * static_cast<size_t>(dim3)));
        bspmap::Tensor3D basis(dim1, dim2, dim3);
        // Copy data into the tensor
        for (size_t i = 0; i < basis_vector.size(); ++i) {
            basis[static_cast<int>(i)] = basis_vector[i];
        }


        // call C++ function

        double* weight_ptr = weights;
        for (int i = 0; i < size_x; ++i) {
            int interval_index = bspmap::find_interval(
                std::span<const double>(knot_vector, static_cast<size_t>(knot_vector_size)),
                dim2 - 1,  // degree = num_nodes - 1
                x[i]
            );
            std::vector<double> weight_vec = bspmap::compute_weight(
                basis,
                interval_index,
                x[i]
            );

            // copy results to output array
            for (size_t i = 0; i < weight_vec.size(); ++i) {
                weight_ptr[i] = weight_vec[i];
            }

			// move pointer
			weight_ptr += weight_vec.size();

        }
    }

    // ===== debug =====
    BSPMAP_API void bspmap_debug_print(const char* msg) {
        std::cout << "[bspmap debug] " << msg << std::endl;
    }

} // extern "C"

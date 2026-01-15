#include "bspmap.h"
#include "basisfunc.h"
#include <iostream>
#include "tensor.h"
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

// ===== B-spline 基函数计算 =====
BSPMAP_API void bspmap_deboor_cox(
    const double* knot_vector,
    int knot_vector_size,
    int num_nodes, 
    int degree,
    double* result,  // 输出数组，由调用者分配
    int* result_size // 输出：结果数组大小
) {
    // 调用 C++ 函数，使用 std::span 包装指针
    bspmap::Tensor basis = bspmap::deboor_cox(
        std::span<const double>(knot_vector, knot_vector_size),
        num_nodes, 
        degree
    );
    
    // 复制结果到输出数组
    const size_t size = basis.size();
    *result_size = static_cast<int>(size);
    for (size_t i = 0; i < size; ++i) {
        result[i] = basis[i];
    }
}

// ===== 调试函数 =====
BSPMAP_API void bspmap_debug_print(const char* msg) {
    std::cout << "[bspmap debug] " << msg << std::endl;
}

} // extern "C"

#pragma once

#include <memory>
#include <span>
#include <tensor.h>
#include <omp.h>

// 内部使用的 B-spline 核心功能
// 这个头文件不对外导出，只在库内部使用

namespace bspmap {

Tensor deboor_cox(std::span<const double> knot_vector, int num_nodes, int degree);

} // namespace bspmap

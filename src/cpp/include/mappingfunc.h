#pragma once

#include <span>
#include <vector>
#include <tensor.h>


namespace bspmap {

    
int find_interval(const std::span<const double>& knot_vector, int degree, double x);

std::vector<double> compute_weight(Tensor3D& basis, int interval_index, double x);


} // namespace bspmap
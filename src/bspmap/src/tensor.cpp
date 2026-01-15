#include "tensor.h"
#include <vector>


namespace bspmap {

Tensor::Tensor(const std::vector<int>& shape)
    : shape_(shape) 
{
    
    this->dimensions_ = shape.size();

    int total_size = 1;
    for (int dim : shape) {
        total_size *= dim;
    }

    data_.resize(total_size, 0.0);
}

double& Tensor::operator[](std::vector<int> indices) {
    int index = 0;
    for (int d = 0; d < dimensions_; ++d) {
        index *= shape_[d];
        index += indices[d];
    }
    return data_[index];
}

const double& Tensor::operator[](int index) const {
    return data_[index];
}

const double& Tensor::operator[](std::vector<int> indices) const {
    int index = 0;
    for (int d = 0; d < dimensions_; ++d) {
        index *= shape_[d];
        index += indices[d];
    }
    return data_[index];
}

const double& Tensor::get(std::vector<int> indices) const {
    int index = 0;
    for (int d = 0; d < dimensions_; ++d) {
        index *= shape_[d];
        index += indices[d];
    }
    return data_[index];
}

const size_t Tensor::size() const {
    return data_.size();
}

}
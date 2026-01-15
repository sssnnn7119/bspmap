
#include <vector>
#include "tensor.h"
#include <span>

namespace bspmap {

Tensor::Tensor(const std::vector<int>& shape)
    : shape_(shape) 
{
    
    this->dimensions_ = static_cast<int>(shape.size());

    int total_size = 1;
    for (int dim : shape) {
        total_size *= dim;
    }

    data_.resize(static_cast<size_t>(total_size), 0.0);
}

Tensor::Tensor(const std::vector<int>& shape, const std::vector<double>& data)
    : shape_(shape), data_(data) 
{
    this->dimensions_ = static_cast<int>(shape.size());
}

double& Tensor::operator[](int index) {
    return data_[index];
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


Tensor2D::Tensor2D(int rows, int cols)
    : Tensor({rows, cols}) {}

double& Tensor2D::at(int row, int col) {
    return this->operator[]({row, col});
}

const double& Tensor2D::at(int row, int col) const {
    return this->operator[]({row, col});
}

std::span<double> Tensor2D::row(int index) {
    auto shape = get_shape();
    int cols = shape[1];
    return std::span<double>(&data_[index * cols], cols);
}

Tensor3D::Tensor3D(int dim1, int dim2, int dim3)
    : Tensor({dim1, dim2, dim3}) {}

double& Tensor3D::at(int i, int j, int k) {
    return this->operator[]({i, j, k});
}

const double& Tensor3D::at(int i, int j, int k) const {
    return this->operator[]({i, j, k});
}

std::vector<std::span<double>> Tensor3D::slice(int index) {
    std::vector<std::span<double>> slices;
    auto shape = get_shape();
    int dim2 = shape[1];
    int dim3 = shape[2];
    slices.reserve(static_cast<size_t>(dim2));
    for (int j = 0; j < dim2; ++j) {
        std::span<double> span_now = std::span<double>(&data_[static_cast<size_t>(index * dim2 * dim3) + static_cast<size_t>(j * dim3)], static_cast<size_t>(dim3));
        slices.push_back(span_now);
    }
    
    return slices;
}


}
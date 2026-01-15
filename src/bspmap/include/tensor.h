#pragma once

#include <vector>


namespace bspmap {
class Tensor{
    private:
        std::vector<double> data_;
        std::vector<int> shape_;
        int dimensions_;
    public:
        Tensor(const std::vector<int>& shape);
        double& operator[](std::vector<int> indices);
        const double& operator[](int index) const;
        const double& operator[](std::vector<int> indices) const;
        const size_t size() const;

        const double& get(std::vector<int> indices) const;
};
} // namespace bspmap
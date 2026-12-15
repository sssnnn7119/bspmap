#include <bspmap.h>

#include <array>
#include <cmath>
#include <iostream>

int main()
{
    // A clamped, single-span quadratic spline is a Bernstein polynomial.
    constexpr int degree = 2;
    constexpr int nodes = 3;
    constexpr int width = degree + 1;
    constexpr int stride = width * width;
    constexpr std::array knots{0., 0., 0., 1., 1., 1.};
    std::array<double, (nodes + degree) * stride> table{};
    bspmap_deboor_cox(knots.data(), static_cast<int>(knots.size()), nodes, degree, table.data());

    // The C API returns the full table, including the repeated end knots.
    const auto *basis = table.data() + degree * stride;
    std::array x{0., 0.25, 1.};
    std::array<double, 3 * width> weights{};
    std::array<int, 3> offsets{-1, -1, -1};
    bspmap_compute_weight(basis, 1, width, width, knots.data(), static_cast<int>(knots.size()),
                          x.data(), static_cast<int>(x.size()), weights.data(), offsets.data());

    for (std::size_t i = 0; i < x.size(); ++i)
    {
        const double u = x[i];
        const std::array expected{(1 - u) * (1 - u), 2 * u * (1 - u), u * u};
        for (std::size_t j = 0; j < width; ++j)
        {
            const double value = weights[i * width + j];
            if (offsets[i] != 0 || !std::isfinite(value) || std::abs(value - expected[j]) > 1e-13)
            {
                std::cerr << "Unexpected basis weight at sample " << i << ", column " << j << '\n';
                return 1;
            }
        }
    }
    return 0;
}

"""Invariants shared by uniform, periodic and clamped B-spline bases."""

import numpy as np
import pytest

from bspmap import Basis, BasisCircular, BasisClamped


@pytest.mark.parametrize("basis_type", [Basis, BasisClamped, BasisCircular])
@pytest.mark.parametrize("degree", [1, 2, 3])
def test_partition_of_unity(basis_type, degree):
    basis = basis_type(num_cps=6, degree=degree)
    x = np.linspace(0.0, 1.0, 31)
    for derivative in (0, 1, 2):
        weights, indices = basis.get_weight(x, derivative)
        assert weights.shape == indices.shape == (len(x), degree + 1)
        assert np.all((0 <= indices) & (indices < basis.num_cps))
        np.testing.assert_allclose(
            weights.sum(axis=1), float(derivative == 0), atol=1e-11
        )
        if derivative == 0:
            assert np.min(weights) >= -1e-12


def test_clamped_endpoints_interpolate_control_points():
    weights, indices = BasisClamped(6, 3).get_weight(np.array([0.0, 1.0]))
    np.testing.assert_array_equal(indices, [[0, 1, 2, 3], [2, 3, 4, 5]])
    np.testing.assert_allclose(weights, [[1, 0, 0, 0], [0, 0, 0, 1]], atol=1e-13)


@pytest.mark.parametrize("order", [0, 1, 2])
def test_cubic_periodic_seam(order):
    basis = BasisCircular(6, 3)
    weights, indices = basis.get_weight(np.array([0.0, 1.0]), order)
    # Compare coefficients of the same control points after periodic wrapping.
    rows = np.zeros((2, basis.num_cps))
    rows[np.arange(2)[:, None], indices] = weights
    np.testing.assert_allclose(rows[0], rows[1], atol=1e-11)


def test_unsupported_derivative():
    with pytest.raises(ValueError, match="derivative"):
        Basis(4, 3).get_weight(np.array([0.5]), 3)

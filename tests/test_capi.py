"""Exercise the native library through its public ctypes bindings."""

from importlib.metadata import version

import numpy as np
import pytest

import bspmap


def test_native_version_matches_distribution():
    assert bspmap.get_version() == bspmap.__version__ == version("bspmap")


def test_interval_offsets():
    knots = np.array([0.0, 0.0, 0.0, 0.25, 0.75, 1.0, 1.0, 1.0])
    x = np.array([0.0, 0.1, 0.35, 0.6, 0.9, 1.0])
    offsets = bspmap.find_interval(knots, 2, x)
    np.testing.assert_array_equal(offsets, [0, 0, 1, 1, 2, 2])
    basis = bspmap.deboor_cox(knots, 5, 2)
    assert basis.shape == (3, 3, 3)
    _, indices = bspmap.compute_weight(basis, knots, x)
    np.testing.assert_array_equal(indices, offsets)


def test_quadratic_bernstein_polynomials():
    knots = np.repeat([0.0, 1.0], 3)
    basis = bspmap.deboor_cox(knots, 3, 2)
    x = np.linspace(0.0, 1.0, 9)
    expected = [
        ((1 - x) ** 2, 2 * x * (1 - x), x**2),
        (2 * x - 2, 2 - 4 * x, 2 * x),
        (x * 0 + 2, x * 0 - 4, x * 0 + 2),
    ]
    for columns in expected:
        weights, offsets = bspmap.compute_weight(basis, knots, x)
        np.testing.assert_allclose(weights, np.column_stack(columns), atol=1e-14)
        np.testing.assert_array_equal(offsets, 0)
        basis = bspmap.basis_derivative(basis)


def test_invalid_basis_shape():
    with pytest.raises(ValueError, match="3D"):
        bspmap.compute_weight(np.zeros((2, 2)), np.array([0.0, 1.0]), np.array([0.5]))

"""Tensor-product mapping and independent checks of its derivatives."""

import numpy as np
import pytest

from bspmap import BSP, BasisClamped


@pytest.fixture
def surface():
    u, v = np.meshgrid(np.linspace(0, 1, 6), np.linspace(0, 1, 4), indexing="ij")
    points = np.stack([u, v, np.sin(np.pi * u) * np.cos(np.pi * v)], axis=-1)
    return BSP(
        [BasisClamped(6, 3), BasisClamped(4, 3)], 3, [6, 4], points.reshape(-1, 3)
    )


def test_surface_control_point_order(surface):
    x = np.array([[0.0, 0.0], [0.0, 1.0], [1.0, 0.0], [1.0, 1.0], [0.4, 0.25]])
    weights, indices = surface.get_weights(x)
    assert weights.shape == indices.shape == (5, 16)
    np.testing.assert_allclose(weights.sum(axis=1), 1.0, atol=1e-13)
    mapped = surface.map(x)
    np.testing.assert_allclose(
        mapped[:4], surface.control_points[[0, 3, 20, 23]], atol=1e-13
    )
    expected = np.einsum("ij,ijk->ik", weights, surface.control_points[indices])
    np.testing.assert_allclose(mapped, expected, atol=1e-13)


@pytest.mark.parametrize(
    "order, axis", [((1, 0), 0), ((0, 1), 1), ((2, 0), 0), ((1, 1), 1)]
)
def test_surface_derivative(surface, order, axis):
    x = np.array([[0.12, 0.23], [0.45, 0.61], [0.84, 0.78]])
    lower = list(order)
    lower[axis] -= 1
    step = 1e-5
    delta = np.eye(2)[axis] * step
    fd = (surface.map(x + delta, lower) - surface.map(x - delta, lower)) / (2 * step)
    np.testing.assert_allclose(surface.map(x, list(order)), fd, rtol=1e-7, atol=1e-8)

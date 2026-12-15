"""Round trips must preserve the basis, control grid and numerical response."""

from io import BytesIO

import numpy as np
import pytest

from bspmap import BSP, Basis, BasisCircular, BasisClamped


@pytest.mark.parametrize("in_memory", [True, False], ids=["buffer", "file"])
@pytest.mark.parametrize("basis_type", [Basis, BasisCircular, BasisClamped])
def test_round_trip(tmp_path, basis_type, in_memory):
    rng = np.random.default_rng(41)
    original = BSP(
        [basis_type(5, 2), BasisClamped(6, 2)], 2, [5, 6], rng.random((30, 3))
    )
    target = BytesIO() if in_memory else tmp_path / "model.npz"
    original.save(target)
    if in_memory:
        target.seek(0)
    loaded = BSP.load(target)
    assert loaded.size == original.size
    assert loaded.degree == original.degree
    assert loaded.input_dimension == 2
    assert loaded.output_dimension == 3
    np.testing.assert_array_equal(loaded.control_points, original.control_points)
    for a, b in zip(loaded._basis, original._basis, strict=True):
        assert type(a) is type(b)
        np.testing.assert_array_equal(a.knots, b.knots)
    x = rng.random((10, 2))
    for derivative in (None, [1, 0], [0, 1]):
        np.testing.assert_allclose(
            loaded.map(x, derivative), original.map(x, derivative)
        )

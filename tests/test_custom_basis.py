"""A user-defined basis is resolved by name when reading an archive."""

import numpy as np

from bspmap import BSP, Basis
from bspmap.basis import BasisFactory


class MyCustomBasis(Basis):
    def _build_knots(self, degree, num_cps):
        return super()._build_knots(degree, num_cps) * 0.9 + 0.05


def test_custom_basis_auto_register(tmp_path):
    assert isinstance(BasisFactory.create("MyCustomBasis", 5, 2), MyCustomBasis)
    basis = MyCustomBasis(5, 2)
    original = BSP(
        [basis, Basis(6, 2)], 2, [5, 6], np.arange(60, dtype=float).reshape(30, 2)
    )
    path = tmp_path / "custom.npz"
    original.save(path)
    loaded = BSP.load(path)
    assert isinstance(loaded._basis[0], MyCustomBasis)
    np.testing.assert_array_equal(loaded._basis[0].knots, basis.knots)
    x = np.array([[0.2, 0.5], [0.7, 0.8]])
    np.testing.assert_allclose(loaded.map(x), original.map(x))

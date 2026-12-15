"""Check that archives can be reused independently of restored objects."""

from io import BytesIO

import numpy as np

from bspmap import BSP, Basis, BasisClamped


def test_multiple_snapshots(tmp_path):
    storage = {}
    for name, basis, size, outputs in [
        ("first", Basis, 5, 3),
        ("second", BasisClamped, 6, 2),
    ]:
        controls = np.arange(size**2 * outputs, dtype=float).reshape(-1, outputs)
        model = BSP([basis(size, 2), basis(size, 2)], 2, [size, size], controls)
        storage[name] = BytesIO()
        model.save(storage[name])
        model.control_points[:] = 0

    for name in reversed(storage):
        buffer = storage[name]
        buffer.seek(0)
        first = BSP.load(buffer)
        path = tmp_path / f"{name}.npz"
        path.write_bytes(buffer.getvalue())
        second = BSP.load(path)
        first.control_points[:] = -1
        assert second.size == ((5, 5) if name == "first" else (6, 6))
        assert second.output_dimension == (3 if name == "first" else 2)
        np.testing.assert_array_equal(
            second.control_points.ravel(), np.arange(second.control_points.size)
        )

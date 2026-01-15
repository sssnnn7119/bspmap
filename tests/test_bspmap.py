
import bspmap


def test_version():
    """Test that we can get the version."""
    version = bspmap.get_version()
    assert isinstance(version, str)
    assert len(version) > 0


def test_import():
    """Test that the module imports correctly."""
    assert hasattr(bspmap, 'get_version')


# TODO: Add more tests for your B-spline functionality

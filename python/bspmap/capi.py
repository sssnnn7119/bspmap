"""
C API bindings for bspmap using ctypes.
Direct low-level interface to the C library.
"""

import ctypes
import os
import sys
from pathlib import Path
from typing import List, Tuple

import numpy as np


# Locate the DLL
def _find_dll() -> Path:
    """Find the bspmap DLL in the package directory."""
    package_dir = Path(__file__).parent
    dll_dir = package_dir / "bin"
    
    if sys.platform == "win32":
        dll_name = "bspmap.dll"
    elif sys.platform == "darwin":
        dll_name = "libbspmap.dylib"
    else:
        dll_name = "libbspmap.so"
    
    dll_path = dll_dir / dll_name
    
    if not dll_path.exists():
        raise FileNotFoundError(
            f"Could not find {dll_name} in {dll_dir}. "
            "Please ensure the library is built and copied to the package directory."
        )
    
    return dll_path


# Load the DLL
_dll_path = _find_dll()
_lib = ctypes.CDLL(str(_dll_path))


# ==================== C API Function Declarations ====================

# ----- Version Info -----
_lib.bspmap_get_version.argtypes = []
_lib.bspmap_get_version.restype = ctypes.c_char_p


# ----- B-spline Basis Functions -----
_lib.bspmap_deboor_cox.argtypes = [
    ctypes.POINTER(ctypes.c_double),  # knot_vector
    ctypes.c_int,                      # knot_vector_size
    ctypes.c_int,                      # num_nodes
    ctypes.c_int,                      # degree
    ctypes.POINTER(ctypes.c_double),  # result (output)
    ctypes.POINTER(ctypes.c_int)       # result_size (output)
]
_lib.bspmap_deboor_cox.restype = None


# ----- Debug Functions -----
_lib.bspmap_debug_print.argtypes = [ctypes.c_char_p]
_lib.bspmap_debug_print.restype = None


# ==================== Python Wrapper Functions ====================

def get_version() -> str:
    """Get the version of the bspmap library.
    
    Returns:
        str: Version string (e.g., "0.1.0")
    """
    version_bytes = _lib.bspmap_get_version()
    return version_bytes.decode('utf-8')


def deboor_cox(knot_vector: List[float], num_nodes: int, degree: int) -> List[float]:
    """Compute B-spline basis functions using the Cox-de Boor recursion formula.
    
    Args:
        knot_vector: List of knot values, with length = num_nodes + degree
        num_nodes: Number of control points
        degree: Degree of the B-spline
    
    Returns:
        np.ndarray: 2D array of basis function values with shape (intervals, pt_index, degree)
    """
    # Convert input to ctypes arrays
    knot_vector_size = len(knot_vector)
    knot_array = (ctypes.c_double * knot_vector_size)(*knot_vector)
    
    # Prepare output buffers
    # Tensor size: [interval_size, num_control_points_interval, degree + 1]
    # where interval_size = num_nodes + degree - 1
    interval_size = num_nodes + degree

    result_array = np.zeros((interval_size, degree + 1, degree + 1), dtype=np.float64)
    
    result_array_ptr = result_array.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    result_size = ctypes.c_int()
    
    # Call C function
    _lib.bspmap_deboor_cox(
        knot_array,
        knot_vector_size,
        num_nodes,
        degree,
        result_array_ptr,
        ctypes.byref(result_size)
    )

    return result_array[degree:interval_size-degree]


def debug_print(msg: str) -> None:
    """Print a debug message through the C library.
    
    Args:
        msg: Message to print
    """
    _lib.bspmap_debug_print(msg.encode('utf-8'))


# ==================== Public API ====================

__all__ = [
    'get_version',
    'deboor_cox',
    'debug_print',
]

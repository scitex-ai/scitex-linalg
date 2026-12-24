#!/usr/bin/env python3
"""Device selection in the vendored converters.

No mocks: these run against whatever hardware the host has. On a host whose
GPU is visible but unsupported by the installed Torch build (kernel launches
fail with cudaErrorNoKernelImageForDevice), the default device must still be
one on which kernels run.
"""

import pytest

torch = pytest.importorskip("torch")

import numpy as np


def test_default_device_runs_a_kernel_on_converted_input():
    # Arrange
    from scitex_linalg._vendor_decorators._converters import to_torch

    (tensor,) = to_torch(np.ones(3, dtype=np.float32))

    # Act
    result = (tensor + 1).cpu().tolist()

    # Assert
    assert result == [2.0, 2.0, 2.0]


def test_cuda_is_usable_never_claims_cuda_without_a_visible_device():
    # Arrange
    from scitex_linalg._vendor_decorators._converters import _cuda_is_usable

    visible = torch.cuda.is_available()

    # Act
    usable = _cuda_is_usable()

    # Assert
    assert usable <= visible

"""Vendored copies of scitex.decorators (numpy_fn / torch_fn / wrap).

Adapted from SciTeX Python under AGPL-3.0-only. See the repository LICENSE.
https://github.com/scitex-ai/scitex-python
"""

from ._numpy_fn import numpy_fn
from ._torch_fn import torch_fn
from ._wrap import wrap

__all__ = ["numpy_fn", "torch_fn", "wrap"]

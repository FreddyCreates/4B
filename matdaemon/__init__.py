"""Public MatDaemon SDK API."""

from .matdaemon import (
    BackendName,
    CudaUnavailableError,
    MatDaemon,
    MatrixHelperDaemon,
    MatrixResult,
    MatrixTask,
    MemoryPolicy,
    VectorizedMatrixMultiplier,
    cuda_available,
    matmul,
    register_signal_handler,
    resolve_backend,
    validate_matrices,
)
from .physics import (
    PHYSICS_ALGORITHMS,
    get_physics_algorithm,
    pairwise_distances,
    pairwise_squared_distances,
)
from .platform import PLATFORM_SURFACES, get_platform_manifest

__version__ = "0.3.2"

__all__ = [
    "BackendName",
    "CudaUnavailableError",
    "MatDaemon",
    "MatrixHelperDaemon",
    "MatrixResult",
    "MatrixTask",
    "MemoryPolicy",
    "PHYSICS_ALGORITHMS",
    "PLATFORM_SURFACES",
    "VectorizedMatrixMultiplier",
    "cuda_available",
    "get_physics_algorithm",
    "get_platform_manifest",
    "matmul",
    "pairwise_distances",
    "pairwise_squared_distances",
    "register_signal_handler",
    "resolve_backend",
    "validate_matrices",
]

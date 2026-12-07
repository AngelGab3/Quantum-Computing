"""qclab: Motor físico-matemático y visualización para computación cuántica."""

from qclab.viz import (
    AMBER_ACC,
    BLACK_MAIN,
    CREAM_BG,
    GRAY_MUTED,
    NAVY_ACC,
    PURE_BLACK,
    ROSE_ACC,
    TURQ_ACC,
    TURQ_BG,
    TURQ_BRIGHT,
    apply_qclab_style,
    binomial_confidence_band,
    bloch_vector,
    density_amplitude_phase,
    phase_colormap,
    plot_bloch_ball,
    plot_density_phase,
    plot_shot_convergence,
    state_to_density_matrix,
)

__version__ = "0.1.0"

__all__ = [
    "__version__",
    "BLACK_MAIN",
    "TURQ_ACC",
    "TURQ_BRIGHT",
    "CREAM_BG",
    "TURQ_BG",
    "GRAY_MUTED",
    "PURE_BLACK",
    "NAVY_ACC",
    "ROSE_ACC",
    "AMBER_ACC",
    "apply_qclab_style",
    "phase_colormap",
    "state_to_density_matrix",
    "bloch_vector",
    "density_amplitude_phase",
    "binomial_confidence_band",
    "plot_density_phase",
    "plot_bloch_ball",
    "plot_shot_convergence",
]

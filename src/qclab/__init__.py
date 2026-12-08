"""qclab: Motor físico-matemático y visualización para computación cuántica."""

from qclab import amplitudes, viz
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
    draw_phasor,
    phase_colormap,
    plot_interference_fringes,
    plot_matrix_phase,
    plot_simplex_vs_amplitudes,
    setup_argand_axes,
)

__version__ = "0.1.0"

__all__ = [
    "__version__",
    "viz",
    "amplitudes",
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
    "setup_argand_axes",
    "draw_phasor",
    "plot_simplex_vs_amplitudes",
    "plot_interference_fringes",
    "plot_matrix_phase",
]

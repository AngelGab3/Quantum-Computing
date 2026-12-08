"""Visualización científica y primitivas geométricas para ``qclab``.

Sincronizado con la paleta «Turquesa Cuántico» de ``Common/qc_notes.sty``
y las definiciones de ``CONVENCIONES_MATEMATICAS.md``.
"""

from __future__ import annotations

from typing import Sequence

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
from cycler import cycler
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Circle, Rectangle

# ============ PALETA EDITORIAL: TURQUESA CUÁNTICO & PAPEL CÁLIDO ============
BLACK_MAIN = "#1A1A1A"
TURQ_ACC = "#007F8C"
TURQ_BRIGHT = "#14B8A6"
CREAM_BG = "#FBF8F1"
TURQ_BG = "#EAF7F6"
GRAY_MUTED = "#6E777A"
PURE_BLACK = "#0D0D0D"
NAVY_ACC = "#1B365D"
ROSE_ACC = "#C83E5B"
AMBER_ACC = "#D97706"


def apply_qclab_style(dpi: int = 120) -> None:
    """Configura ``matplotlib.rcParams`` con la identidad visual Turquesa Cuántico."""
    mpl.rcParams.update({
        "figure.facecolor": CREAM_BG,
        "figure.dpi": dpi,
        "axes.facecolor": CREAM_BG,
        "axes.edgecolor": GRAY_MUTED,
        "axes.linewidth": 0.9,
        "axes.labelcolor": BLACK_MAIN,
        "axes.titlecolor": BLACK_MAIN,
        "axes.titleweight": "bold",
        "axes.titlesize": 12,
        "axes.labelsize": 10.5,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.grid": True,
        "axes.prop_cycle": cycler(
            color=[TURQ_ACC, NAVY_ACC, ROSE_ACC, AMBER_ACC, TURQ_BRIGHT, BLACK_MAIN]
        ),
        "grid.color": GRAY_MUTED,
        "grid.linestyle": ":",
        "grid.linewidth": 0.7,
        "grid.alpha": 0.28,
        "xtick.color": BLACK_MAIN,
        "ytick.color": BLACK_MAIN,
        "xtick.labelsize": 9.5,
        "ytick.labelsize": 9.5,
        "text.color": BLACK_MAIN,
        "legend.frameon": True,
        "legend.facecolor": TURQ_BG,
        "legend.edgecolor": TURQ_ACC,
        "legend.fontsize": 9.5,
    })


def phase_colormap() -> mpl.colors.Colormap:
    """Devuelve un mapa cromático cíclico continuo para fases en ``[-pi, pi]``."""
    anchors = [
        ROSE_ACC,    # -pi
        NAVY_ACC,    # -pi/2
        TURQ_ACC,    #  0
        AMBER_ACC,   # +pi/2
        ROSE_ACC,    # +pi
    ]
    return LinearSegmentedColormap.from_list("qclab_phase", anchors, N=256)


def setup_argand_axes(
    ax: plt.Axes | None = None,
    lim: float = 1.35,
    title: str = "",
    unit_circle: bool = True,
) -> plt.Axes:
    """Crea o formatea ejes del plano complejo C con círculo unitario U(1)."""
    apply_qclab_style()
    if ax is None:
        _, ax = plt.subplots(figsize=(5.0, 5.0))
    ax.set_xlim(-lim, lim)
    ax.set_ylim(-lim, lim)
    ax.set_aspect("equal", adjustable="box")
    ax.axhline(0.0, color=GRAY_MUTED, lw=0.9, alpha=0.6, zorder=1)
    ax.axvline(0.0, color=GRAY_MUTED, lw=0.9, alpha=0.6, zorder=1)
    if unit_circle:
        circle = Circle(
            (0.0, 0.0),
            1.0,
            facecolor="none",
            edgecolor=GRAY_MUTED,
            linestyle="--",
            linewidth=1.1,
            alpha=0.75,
            zorder=2,
        )
        ax.add_patch(circle)
    ax.set_xlabel(r"$\operatorname{Re}(z)$")
    ax.set_ylabel(r"$\operatorname{Im}(z)$")
    if title:
        ax.set_title(title, pad=9)
    return ax


def draw_phasor(
    ax: plt.Axes,
    z: complex,
    origin: complex = 0j,
    color: str = TURQ_ACC,
    label: str | None = None,
    lw: float = 2.2,
    ls: str = "-",
) -> None:
    """Dibuja un número complejo ``z`` como vector fasorial desde ``origin``."""
    ox, oy = float(np.real(origin)), float(np.imag(origin))
    dx, dy = float(np.real(z)), float(np.imag(z))
    ax.annotate(
        "",
        xy=(ox + dx, oy + dy),
        xytext=(ox, oy),
        arrowprops=dict(
            arrowstyle="-|>,head_length=0.52,head_width=0.30",
            color=color,
            lw=lw,
            ls=ls,
            shrinkA=0,
            shrinkB=0,
        ),
        zorder=4,
    )
    if label:
        ax.text(
            ox + dx * 1.08,
            oy + dy * 1.08,
            label,
            color=color,
            fontsize=10.0,
            fontweight="bold",
            ha="center",
            va="center",
            zorder=5,
        )


def plot_simplex_vs_amplitudes(
    prob_vecs: Sequence[np.ndarray | Sequence[float]],
    amp_vecs: Sequence[np.ndarray | Sequence[float]],
    labels_p: Sequence[str] | None = None,
    labels_a: Sequence[str] | None = None,
) -> tuple[plt.Figure, tuple[plt.Axes, plt.Axes]]:
    """Compara el símplex clásico Delta_1 (norma l_1) frente al círculo S^1 (norma l_2)."""
    apply_qclab_style()
    fig, (ax_p, ax_a) = plt.subplots(1, 2, figsize=(10.4, 4.7))

    # Panel izquierdo: Símplex l_1 en R_+^2
    ax_p.plot([0.0, 1.0], [1.0, 0.0], color=TURQ_ACC, lw=2.4, label=r"$\Delta_1:\ p_0 + p_1 = 1$")
    ax_p.fill([0.0, 1.0, 0.0], [0.0, 0.0, 1.0], color=TURQ_BG, alpha=0.55)
    palette = [NAVY_ACC, ROSE_ACC, AMBER_ACC, TURQ_ACC, BLACK_MAIN]
    for idx, p in enumerate(prob_vecs):
        arr = np.asarray(p, dtype=float).ravel()
        col = palette[idx % len(palette)]
        lbl = labels_p[idx] if labels_p is not None and idx < len(labels_p) else None
        ax_p.scatter([arr[0]], [arr[1]], color=col, s=55, zorder=5, label=lbl)
    ax_p.set_xlim(-0.15, 1.25)
    ax_p.set_ylim(-0.15, 1.25)
    ax_p.set_aspect("equal", adjustable="box")
    ax_p.axhline(0.0, color=GRAY_MUTED, lw=0.8, alpha=0.5)
    ax_p.axvline(0.0, color=GRAY_MUTED, lw=0.8, alpha=0.5)
    ax_p.set_xlabel(r"$p_0$")
    ax_p.set_ylabel(r"$p_1$")
    ax_p.set_title(r"Espacio Clásico $\Delta_1$ ($\|p\|_1 = 1,\ p_j \geq 0$)")
    ax_p.legend(loc="upper right", fontsize=8.5)

    # Panel derecho: Círculo unitario l_2 en R^2
    theta = np.linspace(0.0, 2.0 * np.pi, 300)
    ax_a.plot(np.cos(theta), np.sin(theta), color=TURQ_ACC, lw=2.2, label=r"$S^1:\ \alpha_0^2 + \alpha_1^2 = 1$")
    ax_a.axhline(0.0, color=GRAY_MUTED, lw=0.8, alpha=0.5)
    ax_a.axvline(0.0, color=GRAY_MUTED, lw=0.8, alpha=0.5)
    for idx, a in enumerate(amp_vecs):
        arr = np.asarray(a, dtype=float).ravel()
        col = palette[idx % len(palette)]
        lbl = labels_a[idx] if labels_a is not None and idx < len(labels_a) else None
        ax_a.annotate(
            "",
            xy=(arr[0], arr[1]),
            xytext=(0.0, 0.0),
            arrowprops=dict(arrowstyle="-|>,head_length=0.48,head_width=0.28", color=col, lw=2.0),
            zorder=4,
        )
        ax_a.scatter([arr[0]], [arr[1]], color=col, s=42, zorder=5, label=lbl)
    ax_a.set_xlim(-1.3, 1.3)
    ax_a.set_ylim(-1.3, 1.3)
    ax_a.set_aspect("equal", adjustable="box")
    ax_a.set_xlabel(r"$\alpha_0$")
    ax_a.set_ylabel(r"$\alpha_1$")
    ax_a.set_title(r"Amplitudes Reales $S^1$ ($\|\alpha\|_2 = 1$)")
    ax_a.legend(loc="upper right", fontsize=8.5)

    plt.tight_layout()
    return fig, (ax_p, ax_a)


def plot_interference_fringes(
    phases: np.ndarray | Sequence[float],
    probs_0: np.ndarray | Sequence[float],
    probs_1: np.ndarray | Sequence[float],
    classical_ref: float | None = 0.5,
    title: str = "Franjas de Interferencia",
    ax: plt.Axes | None = None,
) -> plt.Axes:
    """Grafica ``P(0)`` y ``P(1)`` frente a la fase relativa y el límite clásico."""
    apply_qclab_style()
    ph = np.asarray(phases, dtype=float)
    p0 = np.asarray(probs_0, dtype=float)
    p1 = np.asarray(probs_1, dtype=float)

    if ax is None:
        _, ax = plt.subplots(figsize=(6.8, 4.0))

    ax.plot(ph, p0, color=TURQ_ACC, lw=2.3, label=r"$P(0)$ cuántico")
    ax.plot(ph, p1, color=NAVY_ACC, lw=2.1, ls="-.", label=r"$P(1)$ cuántico")
    if classical_ref is not None:
        ax.axhline(
            classical_ref,
            color=ROSE_ACC,
            lw=1.6,
            ls="--",
            label=rf"Límite clásico sin fase ($p={classical_ref:.2f}$)",
        )
    ax.set_xlim(float(np.min(ph)), float(np.max(ph)))
    ax.set_ylim(-0.04, 1.06)
    ax.set_xticks([0.0, np.pi / 2, np.pi, 3 * np.pi / 2, 2 * np.pi])
    ax.set_xticklabels([r"$0$", r"$\pi/2$", r"$\pi$", r"$3\pi/2$", r"$2\pi$"])
    ax.set_xlabel(r"Fase relativa $\varphi$")
    ax.set_ylabel("Probabilidad de detección")
    if title:
        ax.set_title(title, pad=9)
    ax.legend(loc="best")
    return ax


def plot_matrix_phase(
    matrix: np.ndarray,
    row_labels: Sequence[str] | None = None,
    col_labels: Sequence[str] | None = None,
    title: str = "",
    ax: plt.Axes | None = None,
    show_colorbar: bool = True,
    phase_tol: float = 1e-12,
) -> plt.Axes:
    """Diagrama Hinton-Fase para matrices complejas: área ~ |M_jk| y color = arg(M_jk)."""
    apply_qclab_style()
    mat = np.asarray(matrix, dtype=complex)
    if mat.ndim != 2:
        raise ValueError(f"Se esperaba una matriz 2D, se recibió shape={mat.shape}.")
    n_rows, n_cols = mat.shape
    mags = np.abs(mat)
    phases = np.where(mags >= phase_tol, np.angle(mat), 0.0)

    r_lbls = list(row_labels) if row_labels is not None else [str(i) for i in range(n_rows)]
    c_lbls = list(col_labels) if col_labels is not None else [str(j) for j in range(n_cols)]

    if ax is None:
        _, ax = plt.subplots(figsize=(5.0, 4.2))

    cmap = phase_colormap()
    norm = mpl.colors.Normalize(vmin=-np.pi, vmax=np.pi)
    max_mag = max(float(np.max(mags)), 1e-12)

    ax.set_facecolor(CREAM_BG)
    for row in range(n_rows):
        for col in range(n_cols):
            mag = float(mags[row, col])
            if mag < phase_tol:
                continue
            size = 0.84 * (mag / max_mag)
            color = cmap(norm(float(phases[row, col])))
            rect = Rectangle(
                (col - size / 2.0, row - size / 2.0),
                size,
                size,
                facecolor=color,
                edgecolor=BLACK_MAIN,
                linewidth=0.5,
                zorder=3,
            )
            ax.add_patch(rect)

    ax.set_xlim(-0.5, n_cols - 0.5)
    ax.set_ylim(n_rows - 0.5, -0.5)
    ax.set_aspect("equal", adjustable="box")
    ax.set_xticks(range(n_cols))
    ax.set_xticklabels(c_lbls)
    ax.set_yticks(range(n_rows))
    ax.set_yticklabels(r_lbls)
    ax.set_xticks(np.arange(-0.5, n_cols, 1), minor=True)
    ax.set_yticks(np.arange(-0.5, n_rows, 1), minor=True)
    ax.grid(which="minor", color=GRAY_MUTED, linestyle="-", linewidth=0.5, alpha=0.35)
    ax.grid(which="major", visible=False)
    for spine in ("top", "right", "bottom", "left"):
        ax.spines[spine].set_visible(True)
        ax.spines[spine].set_color(GRAY_MUTED)

    if title:
        ax.set_title(title, pad=9)

    if show_colorbar:
        sm = mpl.cm.ScalarMappable(cmap=cmap, norm=norm)
        sm.set_array([])
        cbar = ax.figure.colorbar(sm, ax=ax, fraction=0.046, pad=0.04)
        cbar.set_ticks([-np.pi, -np.pi / 2, 0.0, np.pi / 2, np.pi])
        cbar.set_ticklabels([r"$-\pi$", r"$-\pi/2$", r"$0$", r"$\pi/2$", r"$\pi$"])
        cbar.set_label(r"Fase $\arg(M_{jk})$")

    return ax

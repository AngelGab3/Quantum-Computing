"""Visualización científica e invariantes geométricos para ``qclab``.

Sincronizado con la paleta «Turquesa Cuántico» de ``notes/common/qc_notes.sty``
y las definiciones de ``docs/CONVENTIONS.md``.

Las cuatro funciones núcleo del cálculo físico-matemático quedan declaradas con
contratos estrictos (``NotImplementedError``) para ser completadas bajo el
flujo de *Quantum TDD* (``pytest tests/test_phase0_viz.py``).
"""

from __future__ import annotations

from typing import Sequence

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
from cycler import cycler
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Rectangle
from mpl_toolkits.mplot3d import Axes3D  # noqa: F401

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
    """Devuelve un mapa cromático cíclico continuo para fases en ``[-pi, pi]``.

    - ``-pi`` y ``+pi`` coinciden en carmesí (``ROSE_ACC``) para evitar cortes.
    - ``0`` se ancla en turquesa profundo (``TURQ_ACC``).
    - ``-pi/2`` y ``+pi/2`` pasan por azul marino (``NAVY_ACC``) y ámbar (``AMBER_ACC``).
    """
    anchors = [
        ROSE_ACC,    # -pi
        NAVY_ACC,    # -pi/2
        TURQ_ACC,    #  0
        AMBER_ACC,   # +pi/2
        ROSE_ACC,    # +pi
    ]
    return LinearSegmentedColormap.from_list("qclab_phase", anchors, N=256)


# ============================================================================
# NÚCLEO CON FRICCIÓN COGNITIVA (COMPLETAR Y VALIDAR CON `pytest`)
# ============================================================================


def state_to_density_matrix(state: np.ndarray, atol: float = 1e-10) -> np.ndarray:
    """Convierte un ket ``|psi>`` en ``|psi><psi|`` o valida una matriz ``rho``.

    Parámetros
    ----------
    state : np.ndarray
        - Ket 1D de forma ``(d,)`` o vector columna ``(d, 1)`` (debe estar
          normalizado con ``||psi||_2 == 1`` dentro de ``atol``), o bien
        - Matriz cuadrada de densidad ``(d, d)``.
    atol : float
        Tolerancia numérica para hermiticidad, norma y traza.

    Devuelve
    --------
    np.ndarray
        Matriz de densidad compleja de forma ``(d, d)`` con ``dtype=complex``.

    Lanza
    -----
    ValueError
        Si la dimensión es inválida, el ket no está normalizado, ``rho`` no es
        hermítica (``||rho - rho^dagger||_F > atol``) o ``|Tr(rho) - 1| > atol``.
    """
    raise NotImplementedError(
        "Implementa state_to_density_matrix(state, atol): promueve kets a |psi><psi| "
        "y valida forma cuadrada, hermiticidad y Tr(rho) == 1."
    )


def bloch_vector(state: np.ndarray) -> np.ndarray:
    """Calcula el vector de Bloch ``r = (Tr(rho X), Tr(rho Y), Tr(rho Z))`` en R^3.

    Parámetros
    ----------
    state : np.ndarray
        Estado cuántico de 1 qubit (ket de dimensión 2 o matriz de densidad 2x2).

    Devuelve
    --------
    np.ndarray
        Arreglo real (``float64``) de forma ``(3,)`` con ``||r|| <= 1``.

    Lanza
    -----
    ValueError
        Si el estado no corresponde a 1 qubit (``d != 2``) o es inválido.
    """
    raise NotImplementedError(
        "Implementa bloch_vector(state): valida con state_to_density_matrix, "
        "comprueba d == 2 y calcula r_k = Re(Tr(rho @ sigma_k))."
    )


def density_amplitude_phase(
    state: np.ndarray, phase_tol: float = 1e-12
) -> tuple[np.ndarray, np.ndarray]:
    """Descompone ``rho`` en matrices de magnitud ``|rho_jk|`` y fase ``arg(rho_jk)``.

    Para evitar ruido visual por errores de redondeo cuando ``rho_jk ~ 0``,
    cualquier entrada con ``|rho_jk| < phase_tol`` debe reportar fase ``0.0``.

    Parámetros
    ----------
    state : np.ndarray
        Ket o matriz de densidad válida de dimensión ``d``.
    phase_tol : float
        Umbral debajo del cual la fase se fija en ``0.0``.

    Devuelve
    --------
    tuple[np.ndarray, np.ndarray]
        ``(magnitudes, phases)``, ambos ``float64`` de forma ``(d, d)``, con
        ``magnitudes >= 0`` y ``phases`` en ``[-pi, pi]``.
    """
    raise NotImplementedError(
        "Implementa density_amplitude_phase(state, phase_tol): calcula magnitudes "
        "np.abs(rho) y fases np.angle(rho) enmascaradas a 0.0 si |rho_jk| < phase_tol."
    )


def binomial_confidence_band(
    shots: np.ndarray | Sequence[int], p_true: float, z: float = 1.96
) -> tuple[np.ndarray, np.ndarray]:
    """Calcula la banda gaussiana ``p_true +- z * sqrt(p_true*(1-p_true)/N)``.

    Parámetros
    ----------
    shots : array_like
        Arreglo 1D de enteros positivos con el número de mediciones ``N``.
    p_true : float
        Probabilidad teórica exacta en ``[0, 1]``.
    z : float
        Cuantil normal (``1.96`` corresponde al 95% de confianza).

    Devuelve
    --------
    tuple[np.ndarray, np.ndarray]
        ``(lower, upper)`` recortados al intervalo físico ``[0.0, 1.0]``.

    Lanza
    -----
    ValueError
        Si ``p_true`` está fuera de ``[0, 1]`` o algún ``N <= 0``.
    """
    raise NotImplementedError(
        "Implementa binomial_confidence_band(shots, p_true, z): valida entradas y "
        "devuelve (lower, upper) recortados con np.clip(..., 0.0, 1.0)."
    )


# ============================================================================
# PRIMITIVAS GRÁFICAS REUTILIZABLES (BOILERPLATE RESUELTO)
# ============================================================================


def _default_basis_labels(dim: int) -> list[str]:
    """Genera etiquetas ``|0...0>`` en orden big-endian para ``dim = 2^n``."""
    n_qubits = int(round(np.log2(dim)))
    if 2**n_qubits == dim and n_qubits >= 1:
        return [rf"$|{i:0{n_qubits}b}\rangle$" for i in range(dim)]
    return [rf"$|{i}\rangle$" for i in range(dim)]


def plot_density_phase(
    state: np.ndarray,
    basis_labels: Sequence[str] | None = None,
    title: str = "",
    ax: plt.Axes | None = None,
    show_colorbar: bool = True,
) -> plt.Axes:
    """Dibuja un diagrama Hinton-Fase para ``rho`` (tamaño = ``|rho_jk|``, color = ``arg``)."""
    apply_qclab_style()
    mags, phases = density_amplitude_phase(state)
    dim = mags.shape[0]
    labels = list(basis_labels) if basis_labels is not None else _default_basis_labels(dim)

    if ax is None:
        _, ax = plt.subplots(figsize=(5.4, 4.6))

    cmap = phase_colormap()
    norm = mpl.colors.Normalize(vmin=-np.pi, vmax=np.pi)
    max_mag = max(float(np.max(mags)), 1e-12)

    ax.set_facecolor(CREAM_BG)
    for row in range(dim):
        for col in range(dim):
            mag = float(mags[row, col])
            if mag <= 1e-12:
                continue
            size = 0.86 * (mag / max_mag)
            color = cmap(norm(float(phases[row, col])))
            rect = Rectangle(
                (col - size / 2.0, row - size / 2.0),
                size,
                size,
                facecolor=color,
                edgecolor=BLACK_MAIN,
                linewidth=0.45,
                zorder=3,
            )
            ax.add_patch(rect)

    ax.set_xlim(-0.5, dim - 0.5)
    ax.set_ylim(dim - 0.5, -0.5)
    ax.set_aspect("equal", adjustable="box")
    ax.set_xticks(range(dim))
    ax.set_xticklabels(labels)
    ax.set_yticks(range(dim))
    ax.set_yticklabels(labels)
    ax.set_xticks(np.arange(-0.5, dim, 1), minor=True)
    ax.set_yticks(np.arange(-0.5, dim, 1), minor=True)
    ax.grid(which="minor", color=GRAY_MUTED, linestyle="-", linewidth=0.5, alpha=0.35)
    ax.grid(which="major", visible=False)
    for spine in ("top", "right", "bottom", "left"):
        ax.spines[spine].set_visible(True)
        ax.spines[spine].set_color(GRAY_MUTED)

    if title:
        ax.set_title(title, pad=10)

    if show_colorbar:
        sm = mpl.cm.ScalarMappable(cmap=cmap, norm=norm)
        sm.set_array([])
        cbar = ax.figure.colorbar(sm, ax=ax, fraction=0.046, pad=0.04)
        cbar.set_ticks([-np.pi, -np.pi / 2, 0.0, np.pi / 2, np.pi])
        cbar.set_ticklabels([r"$-\pi$", r"$-\pi/2$", r"$0$", r"$\pi/2$", r"$\pi$"])
        cbar.set_label(r"Fase $\arg(\rho_{jk})$")

    return ax


def plot_bloch_ball(
    states: np.ndarray | Sequence[np.ndarray],
    labels: Sequence[str] | None = None,
    colors: Sequence[str] | None = None,
    title: str = "",
    ax: plt.Axes | None = None,
) -> plt.Axes:
    """Dibuja la bola de Bloch 3D con uno o varios estados puros o mixtos."""
    apply_qclab_style()
    if isinstance(states, np.ndarray) and (
        states.ndim == 1 or (states.ndim == 2 and states.shape in ((2, 1), (2, 2)))
    ):
        state_list = [states]
    else:
        state_list = list(states)

    if ax is None:
        fig = plt.figure(figsize=(5.6, 5.4))
        ax = fig.add_subplot(111, projection="3d")

    ax.set_facecolor(CREAM_BG)
    u = np.linspace(0, 2 * np.pi, 48)
    v = np.linspace(0, np.pi, 24)
    xs = np.outer(np.cos(u), np.sin(v))
    ys = np.outer(np.sin(u), np.sin(v))
    zs = np.outer(np.ones_like(u), np.cos(v))
    ax.plot_surface(xs, ys, zs, color=TURQ_BG, alpha=0.22, edgecolor="none", zorder=0)
    ax.plot_wireframe(
        xs, ys, zs, rstride=4, cstride=6, color=GRAY_MUTED, alpha=0.18, linewidth=0.6
    )

    # Ejes cartesianos y polos cardinales
    for vec, txt, pos in [
        (([0, 0], [0, 0], [-1.15, 1.15]), r"$|0\rangle$", (0, 0, 1.24)),
        (([-1.15, 1.15], [0, 0], [0, 0]), r"$|+\rangle$", (1.25, 0, 0)),
        (([0, 0], [-1.15, 1.15], [0, 0]), r"$|+i\rangle$", (0, 1.25, 0)),
    ]:
        ax.plot(*vec, color=GRAY_MUTED, lw=0.9, ls="--", alpha=0.6)
        ax.text(*pos, txt, color=BLACK_MAIN, fontsize=9.5, ha="center", va="center")
    ax.text(0, 0, -1.25, r"$|1\rangle$", color=BLACK_MAIN, fontsize=9.5, ha="center", va="center")

    palette = list(colors) if colors is not None else [TURQ_ACC, NAVY_ACC, ROSE_ACC, AMBER_ACC]
    for idx, st in enumerate(state_list):
        r = bloch_vector(st)
        norm_r = float(np.linalg.norm(r))
        col = palette[idx % len(palette)]
        lbl = labels[idx] if labels is not None and idx < len(labels) else None
        legend_lbl = f"{lbl} (|r|={norm_r:.2f})" if lbl else None
        ax.quiver(
            0, 0, 0, r[0], r[1], r[2],
            color=col, linewidth=2.3, arrow_length_ratio=0.12, label=legend_lbl
        )
        ax.scatter([r[0]], [r[1]], [r[2]], color=col, s=36, zorder=5)

    ax.set_xlim(-1.1, 1.1)
    ax.set_ylim(-1.1, 1.1)
    ax.set_zlim(-1.1, 1.1)
    ax.set_box_aspect((1, 1, 1))
    ax.set_axis_off()
    ax.view_init(elev=22, azim=35)
    if title:
        ax.set_title(title, pad=8)
    if labels is not None:
        ax.legend(loc="upper left", frameon=True)
    return ax


def plot_shot_convergence(
    shots: np.ndarray | Sequence[int],
    empirical_freqs: np.ndarray | Sequence[float],
    p_true: float,
    label: str = "Frecuencia empírica",
    title: str = "",
    ax: plt.Axes | None = None,
) -> plt.Axes:
    """Grafica la convergencia de la regla de Born con banda de confianza del 95%."""
    apply_qclab_style()
    shots_arr = np.asarray(shots, dtype=float)
    freqs_arr = np.asarray(empirical_freqs, dtype=float)
    lower, upper = binomial_confidence_band(shots_arr, p_true=p_true, z=1.96)

    if ax is None:
        _, ax = plt.subplots(figsize=(6.8, 4.0))

    ax.fill_between(
        shots_arr,
        lower,
        upper,
        color=TURQ_BRIGHT,
        alpha=0.22,
        label=r"Banda 95% ($\pm 1.96\,\sigma$)",
    )
    ax.axhline(p_true, color=NAVY_ACC, linestyle="--", linewidth=1.6, label=f"Teórico ($p={p_true:.3f}$)")
    ax.plot(shots_arr, freqs_arr, color=TURQ_ACC, linewidth=1.9, label=label)
    ax.set_xscale("log")
    ax.set_ylim(-0.03, 1.03)
    ax.set_xlabel("Número de disparos ($N$)")
    ax.set_ylabel(r"Probabilidad estimada $\hat{p}_N$")
    if title:
        ax.set_title(title, pad=8)
    ax.legend(loc="best")
    return ax

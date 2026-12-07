"""Suite Quantum TDD de invariantes físicos para Fase 0 (``qclab.viz``).

Ejecución:
    pytest -v

``TestEditorialTheme`` valida desde el inicio la identidad visual Turquesa Cuántico.
``TestQuantumVizCoreInvariants`` pone a prueba leyes físicas e invariantes matemáticos
de las 4 funciones núcleo que debes implementar en ``src/qclab/viz.py``.
"""

from __future__ import annotations

import matplotlib
matplotlib.use("Agg")

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
import pytest

from qclab.viz import (
    CREAM_BG,
    TURQ_ACC,
    TURQ_BG,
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


def _haar_random_ket(dim: int, rng: np.random.Generator) -> np.ndarray:
    """Genera un ket normalizado aleatorio según la medida de Haar."""
    vec = rng.normal(size=dim) + 1j * rng.normal(size=dim)
    return vec / np.linalg.norm(vec)


class TestEditorialTheme:
    """Pruebas del sistema visual turquesa (deben pasar desde el inicio)."""

    def test_apply_qclab_style_sets_turquoise_palette(self) -> None:
        apply_qclab_style(dpi=150)
        assert mpl.rcParams["figure.facecolor"] == CREAM_BG
        assert mpl.rcParams["axes.facecolor"] == CREAM_BG
        assert mpl.rcParams["legend.facecolor"] == TURQ_BG
        assert mpl.rcParams["legend.edgecolor"] == TURQ_ACC
        cycle_colors = [c["color"] for c in mpl.rcParams["axes.prop_cycle"]]
        assert cycle_colors[0] == TURQ_ACC

    def test_phase_colormap_is_cyclic_at_pi_boundaries(self) -> None:
        cmap = phase_colormap()
        c_neg = np.array(cmap(0.0))
        c_pos = np.array(cmap(1.0))
        assert np.allclose(c_neg, c_pos, atol=1e-6)


class TestQuantumVizCoreInvariants:
    """Invariantes físicos para las 4 funciones núcleo de ``src/qclab/viz.py``."""

    def test_state_to_density_matrix_validation_and_global_phase(self) -> None:
        ket_plus = np.array([1.0, 1.0], dtype=complex) / np.sqrt(2.0)
        rho_from_1d = state_to_density_matrix(ket_plus)
        rho_from_col = state_to_density_matrix(ket_plus.reshape(2, 1))
        rho_phased = state_to_density_matrix(np.exp(1j * 1.23) * ket_plus)

        expected = np.array([[0.5, 0.5], [0.5, 0.5]], dtype=complex)
        assert rho_from_1d.shape == (2, 2)
        assert np.allclose(rho_from_1d, expected, atol=1e-12)
        assert np.allclose(rho_from_col, expected, atol=1e-12)
        assert np.allclose(rho_phased, expected, atol=1e-12)

        # Rechazo de estados inválidos
        with pytest.raises(ValueError):
            state_to_density_matrix(np.array([1.0, 1.0], dtype=complex))  # sin normalizar
        with pytest.raises(ValueError):
            state_to_density_matrix(np.array([[0.5, 1.0], [0.0, 0.5]], dtype=complex))  # no hermítica
        with pytest.raises(ValueError):
            state_to_density_matrix(np.array([[0.7, 0.0], [0.0, 0.7]], dtype=complex))  # traza != 1

    def test_bloch_vector_cardinal_states_and_maximally_mixed(self) -> None:
        ket0 = np.array([1.0, 0.0], dtype=complex)
        ket1 = np.array([0.0, 1.0], dtype=complex)
        ket_plus = (ket0 + ket1) / np.sqrt(2.0)
        ket_minus = (ket0 - ket1) / np.sqrt(2.0)
        ket_plus_i = (ket0 + 1j * ket1) / np.sqrt(2.0)
        ket_minus_i = (ket0 - 1j * ket1) / np.sqrt(2.0)

        assert np.allclose(bloch_vector(ket0), [0.0, 0.0, 1.0], atol=1e-12)
        assert np.allclose(bloch_vector(ket1), [0.0, 0.0, -1.0], atol=1e-12)
        assert np.allclose(bloch_vector(ket_plus), [1.0, 0.0, 0.0], atol=1e-12)
        assert np.allclose(bloch_vector(ket_minus), [-1.0, 0.0, 0.0], atol=1e-12)
        assert np.allclose(bloch_vector(ket_plus_i), [0.0, 1.0, 0.0], atol=1e-12)
        assert np.allclose(bloch_vector(ket_minus_i), [0.0, -1.0, 0.0], atol=1e-12)
        assert np.allclose(bloch_vector(0.5 * np.eye(2, dtype=complex)), [0.0, 0.0, 0.0], atol=1e-12)

    def test_bloch_radius_equals_purity_invariant(self) -> None:
        rng = np.random.default_rng(42)
        for _ in range(15):
            weights = rng.dirichlet([1.0, 1.0, 1.0])
            rho = sum(w * np.outer(k, k.conj()) for w, k in zip(weights, [_haar_random_ket(2, rng) for _ in range(3)]))
            r = bloch_vector(rho)
            purity = float(np.real(np.trace(rho @ rho)))
            assert r.shape == (3,)
            assert np.isrealobj(r)
            assert np.isclose(np.dot(r, r), 2.0 * purity - 1.0, atol=1e-11)
            assert np.linalg.norm(r) <= 1.0 + 1e-11

    def test_density_amplitude_phase_distinguishes_bell_phases_and_masks_zeros(self) -> None:
        phi_plus = np.array([1.0, 0.0, 0.0, 1.0], dtype=complex) / np.sqrt(2.0)
        phi_minus = np.array([1.0, 0.0, 0.0, -1.0], dtype=complex) / np.sqrt(2.0)

        mag_p, ph_p = density_amplitude_phase(phi_plus)
        mag_m, ph_m = density_amplitude_phase(phi_minus)

        assert np.allclose(mag_p, mag_m, atol=1e-12)
        assert np.isclose(mag_p[0, 3], 0.5, atol=1e-12)
        assert np.isclose(ph_p[0, 3], 0.0, atol=1e-12)
        assert np.isclose(abs(ph_m[0, 3]), np.pi, atol=1e-12)

        # Silencio numérico en entradas casi nulas con fase arbitraria
        noisy_rho = np.array([[1.0, -1e-15j], [1e-15j, 0.0]], dtype=complex)
        _, ph_clean = density_amplitude_phase(noisy_rho, phase_tol=1e-12)
        assert ph_clean[0, 1] == 0.0 and ph_clean[1, 0] == 0.0

    def test_binomial_confidence_band_scaling_and_clipping(self) -> None:
        shots = np.array([10, 100, 1000, 10000])
        lower, upper = binomial_confidence_band(shots, p_true=0.5, z=1.96)
        widths = upper - lower

        assert np.all((lower >= 0.0) & (upper <= 1.0))
        # Reducir error estándar x10 requiere x100 shots
        assert np.isclose(widths[1] / widths[3], 10.0, rtol=1e-6)

        low_edge, high_edge = binomial_confidence_band([4], p_true=0.05, z=1.96)
        assert low_edge[0] == 0.0 and high_edge[0] <= 1.0

    def test_plotting_helpers_integration_smoke(self) -> None:
        ket_plus = np.array([1.0, 1.0], dtype=complex) / np.sqrt(2.0)
        ax1 = plot_density_phase(ket_plus, title="Estado |+>")
        ax2 = plot_bloch_ball([ket_plus, 0.5 * np.eye(2)], labels=["|+>", "I/2"], title="Bloch")
        ax3 = plot_shot_convergence([10, 100, 1000], [0.6, 0.52, 0.49], p_true=0.5)
        assert ax1 is not None and ax2 is not None and ax3 is not None
        plt.close("all")

"""Suite Quantum TDD de la Sesión 01: Probabilidad Clásica vs. Amplitudes Complejas.

Ejecución:
    pytest -v

- ``TestVisualSystemReady`` valida que ``qclab.viz`` está operativo desde el inicio.
- ``TestSesion01Invariants`` valida las leyes algebraicas y físicas que debes
  implementar en ``src/qclab/amplitudes.py``.
"""

from __future__ import annotations

import matplotlib
matplotlib.use("Agg")

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
import pytest

from qclab.amplitudes import (
    born_probabilities,
    complex_as_real_matrix,
    interferometer_probabilities,
    is_stochastic_matrix,
    is_unitary_matrix,
)
from qclab.viz import (
    CREAM_BG,
    TURQ_ACC,
    TURQ_BG,
    apply_qclab_style,
    draw_phasor,
    phase_colormap,
    plot_interference_fringes,
    plot_matrix_phase,
    plot_simplex_vs_amplitudes,
    setup_argand_axes,
)


class TestVisualSystemReady:
    """Pruebas del sistema visual turquesa (deben pasar de inmediato)."""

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

    def test_visual_primitives_render_without_error(self) -> None:
        ax_arg = setup_argand_axes(title="Argand")
        draw_phasor(ax_arg, np.exp(1j * np.pi / 4), label=r"$e^{i\pi/4}$")

        fig_sv, _ = plot_simplex_vs_amplitudes(
            [[1.0, 0.0], [0.5, 0.5]],
            [[1.0, 0.0], [1.0 / np.sqrt(2.0), -1.0 / np.sqrt(2.0)]],
        )
        ph = np.linspace(0.0, 2.0 * np.pi, 20)
        ax_fr = plot_interference_fringes(ph, np.cos(ph / 2.0) ** 2, np.sin(ph / 2.0) ** 2)
        b_diel = np.array([[1.0, 1j], [1j, 1.0]]) / np.sqrt(2.0)
        ax_mat = plot_matrix_phase(b_diel, title="Divisor dieléctrico")

        assert ax_arg is not None and fig_sv is not None
        assert ax_fr is not None and ax_mat is not None
        plt.close("all")


class TestSesion01Invariants:
    """Invariantes físicos y algebraicos para ``src/qclab/amplitudes.py``."""

    def test_stochastic_matrix_closure_and_nonnegativity(self) -> None:
        fair_coin = np.array([[0.5, 0.5], [0.5, 0.5]])
        bias_markov = np.array([[0.8, 0.3], [0.2, 0.7]])
        hadamard = np.array([[1.0, 1.0], [1.0, -1.0]]) / np.sqrt(2.0)
        row_stochastic_only = np.array([[0.8, 0.2], [0.3, 0.7]])

        assert is_stochastic_matrix(fair_coin) is True
        assert is_stochastic_matrix(bias_markov) is True
        assert is_stochastic_matrix(bias_markov @ fair_coin) is True
        assert is_stochastic_matrix(hadamard) is False
        assert is_stochastic_matrix(row_stochastic_only) is False
        assert is_stochastic_matrix(np.array([[1.0, 0.0], [0.0, 1j]])) is False

    def test_complex_as_real_matrix_ring_isomorphism(self) -> None:
        z1 = 1.2 - 0.7j
        z2 = -0.4 + 1.5j
        m1 = complex_as_real_matrix(z1)
        m2 = complex_as_real_matrix(z2)

        assert m1.shape == (2, 2)
        assert np.isrealobj(m1)
        assert np.allclose(m1 @ m2, complex_as_real_matrix(z1 * z2), atol=1e-12)
        assert np.allclose(m1.T, complex_as_real_matrix(np.conj(z1)), atol=1e-12)
        assert np.isclose(np.linalg.det(m1), abs(z1) ** 2, atol=1e-12)

    def test_unitary_matrix_characterization(self) -> None:
        hadamard = np.array([[1.0, 1.0], [1.0, -1.0]], dtype=complex) / np.sqrt(2.0)
        dielectric = np.array([[1.0, 1j], [1j, 1.0]], dtype=complex) / np.sqrt(2.0)
        phase_gate = np.diag([1.0, np.exp(1j * 0.85)])
        fair_coin = np.array([[0.5, 0.5], [0.5, 0.5]], dtype=complex)
        shear = np.array([[1.0, 1.0], [0.0, 1.0]], dtype=complex)

        assert is_unitary_matrix(hadamard) is True
        assert is_unitary_matrix(dielectric) is True
        assert is_unitary_matrix(phase_gate) is True
        assert is_unitary_matrix(hadamard @ phase_gate @ dielectric) is True
        assert is_unitary_matrix(fair_coin) is False
        assert is_unitary_matrix(shear) is False

    def test_born_probabilities_normalization_and_global_phase_invariance(self) -> None:
        psi = np.array([1.0 / np.sqrt(3.0), np.sqrt(2.0 / 3.0) * 1j], dtype=complex)
        probs = born_probabilities(psi)
        probs_col = born_probabilities(psi.reshape(2, 1))
        probs_phased = born_probabilities(np.exp(1j * 2.17) * psi)

        assert probs.shape == (2,)
        assert np.isrealobj(probs)
        assert np.allclose(probs, [1.0 / 3.0, 2.0 / 3.0], atol=1e-12)
        assert np.allclose(probs_col, probs, atol=1e-12)
        assert np.allclose(probs_phased, probs, atol=1e-12)

        with pytest.raises(ValueError):
            born_probabilities(np.array([1.0, 1.0], dtype=complex))

    def test_mach_zehnder_interferometer_laws(self) -> None:
        hadamard = np.array([[1.0, 1.0], [1.0, -1.0]], dtype=complex) / np.sqrt(2.0)
        dielectric = np.array([[1.0, 1j], [1j, 1.0]], dtype=complex) / np.sqrt(2.0)

        # Hadamard Mach-Zehnder: P(0) = cos^2(phi/2), P(1) = sin^2(phi/2)
        assert np.allclose(interferometer_probabilities(hadamard, 0.0), [1.0, 0.0], atol=1e-12)
        assert np.allclose(interferometer_probabilities(hadamard, np.pi), [0.0, 1.0], atol=1e-12)
        assert np.allclose(interferometer_probabilities(hadamard, np.pi / 2), [0.5, 0.5], atol=1e-12)

        # Conservación de probabilidad total para divisor dieléctrico
        for phi in np.linspace(0.0, 2.0 * np.pi, 9):
            p = interferometer_probabilities(dielectric, float(phi))
            assert p.shape == (2,)
            assert np.isclose(np.sum(p), 1.0, atol=1e-12)

        with pytest.raises(ValueError):
            interferometer_probabilities(np.array([[0.5, 0.5], [0.5, 0.5]]), 0.0)

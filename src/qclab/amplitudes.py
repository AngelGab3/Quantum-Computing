"""Núcleo matemático de la Sesión 01: Probabilidad clásica vs. amplitudes unitarias.

Este módulo implementa la capa *Quantum TDD* correspondiente a:
``Modulo_00_Probabilidad_Complejos_y_Hilbert/Sesion_01_Probabilidad_a_Amplitudes_Complejas/Lectura_01.pdf``.

Completa las 5 funciones dejando que ``pytest tests/test_s01_amplitudes.py -v``
valide los invariantes físicos y algebraicos sin consultar soluciones externas.
"""

from __future__ import annotations

import numpy as np


def is_stochastic_matrix(matrix: np.ndarray, atol: float = 1e-10) -> bool:
    """Verifica si ``matrix`` es una matriz estocástica por columnas.

    Condiciones (Definición 1.2 de ``Lectura_01.pdf``):
    1. Matriz cuadrada 2D de forma ``(d, d)``.
    2. Entradas esencialmente reales: ``max(|Im(M)|) <= atol``.
    3. No negatividad: ``min(Re(M)) >= -atol``.
    4. Conservación de probabilidad por columnas: ``sum_i Re(M_{ij}) == 1``
       dentro de ``atol`` para toda columna ``j``.
    """
    raise NotImplementedError(
        "Implementa is_stochastic_matrix(matrix, atol): comprueba forma cuadrada, "
        "entradas reales no negativas y suma unitaria por columnas."
    )


def complex_as_real_matrix(z: complex) -> np.ndarray:
    """Devuelve la inmersión matricial real 2x2 de ``z = x + iy`` en M_2(R).

    Definición (Sección 4 de ``Lectura_01.pdf``):
        M(x + iy) = [[x, -y], [y, x]]
    """
    raise NotImplementedError(
        "Implementa complex_as_real_matrix(z): construye [[Re(z), -Im(z)], [Im(z), Re(z)]]."
    )


def is_unitary_matrix(matrix: np.ndarray, atol: float = 1e-10) -> bool:
    """Verifica si ``matrix`` pertenece al grupo unitario U(d): ``U^dagger U = I_d``.

    Comprueba que ``matrix`` sea cuadrada 2D de forma ``(d, d)`` y que la norma
    de Frobenius ``||U^dagger @ U - I_d||_F <= atol``.
    """
    raise NotImplementedError(
        "Implementa is_unitary_matrix(matrix, atol): valida forma cuadrada y "
        "||U^dagger U - I||_F <= atol."
    )


def born_probabilities(amplitudes: np.ndarray, atol: float = 1e-10) -> np.ndarray:
    """Calcula las probabilidades de Born ``P_j = |psi_j|^2`` de un vector de amplitudes.

    Parámetros
    ----------
    amplitudes : np.ndarray
        Vector 1D ``(d,)`` o columna ``(d, 1)`` normalizado en norma l_2:
        ``|sum_j |psi_j|^2 - 1| <= atol``.

    Devuelve
    --------
    np.ndarray
        Arreglo real 1D (``float64``) de forma ``(d,)`` con las probabilidades.

    Lanza
    -----
    ValueError
        Si la forma no corresponde a un vector o si no cumple norma l_2 == 1.
    """
    raise NotImplementedError(
        "Implementa born_probabilities(amplitudes, atol): valida forma y norma l_2 == 1, "
        "y devuelve np.abs(psi)**2 como arreglo 1D real."
    )


def interferometer_probabilities(beam_splitter: np.ndarray, phase_phi: float) -> np.ndarray:
    """Simula un interferómetro de dos caminos ``B @ Phi(phi) @ B @ e_0``.

    Parámetros
    ----------
    beam_splitter : np.ndarray
        Matriz unitaria 2x2 ``B`` (validada mediante ``is_unitary_matrix``).
    phase_phi : float
        Desfase relativo ``phi`` en el brazo inferior: ``Phi(phi) = diag(1, e^{i*phi})``.

    Devuelve
    --------
    np.ndarray
        Arreglo real ``(2,)`` con ``[P(0), P(1)]`` calculado vía ``born_probabilities``.

    Lanza
    -----
    ValueError
        Si ``beam_splitter`` no es una matriz unitaria 2x2.
    """
    raise NotImplementedError(
        "Implementa interferometer_probabilities(beam_splitter, phase_phi): valida B "
        "unitaria 2x2, aplica B @ diag(1, exp(1j*phase_phi)) @ B @ [1, 0] y devuelve Born."
    )

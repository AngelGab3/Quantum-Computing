<div align="center">

# Quantum Computing (`qclab`)
### *From Physical-Mathematical Rigor and Custom Tensor Engines to NISQ & QML Reality*

[![Author](https://img.shields.io/badge/Author-Gabriel_Velázquez-007F8C?style=for-the-badge&logo=github&logoColor=white)](https://github.com/AngelGab3)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Qiskit](https://img.shields.io/badge/Qiskit-1.x%2F2.x-6929C4?style=for-the-badge&logo=qiskit&logoColor=white)](https://qiskit.org/)
[![PennyLane](https://img.shields.io/badge/PennyLane-QML-007F8C?style=for-the-badge)](https://pennylane.ai/)
[![Cirq](https://img.shields.io/badge/Google_Cirq-Stim-4285F4?style=for-the-badge&logo=google&logoColor=white)](https://quantumai.google/cirq)
[![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](LICENSE)

**Language / Idioma:** [English (Current)](README.md) &nbsp;|&nbsp; [Español](README.es.md)

</div>

---

## Philosophy: The «Triad of Rigor» & *Earn the Abstraction*

This repository documents a personal mastery-based study and research program in quantum computing, quantum information, and quantum machine learning. Every unit follows a strict three-stage loop:

1. **Obstruction & Formalism (`notes/`):** LaTeX lecture notes built around guided discovery (*productive failure* before formal definitions).
2. **Custom Engine (`src/qclab/` + `tests/` — *Quantum TDD*):** Core linear algebra, open-system channels, and geometric metrics are implemented from scratch in `NumPy`/`SciPy` and verified against physical invariants (`pytest`) *before* calling high-level SDK abstractions.
3. **Modern SDK Engineering & NISQ Reality:**
   - **Qiskit 1.x/2.x:** Circuits, Primitives (`SamplerV2`, `EstimatorV2`), `PassManager` transpilation, dynamic circuits (`if_test`), and $T_1/T_2$ noise modeling.
   - **PennyLane:** Differentiable quantum programming, parameter-shift gradients, and Quantum Natural Gradient (`Fubini-Study` metric tensor).
   - **Cirq & Stim:** Cross-framework validation and Clifford/surface-code error correction.

---

## Repository Architecture

```text
Quantum-Computing/
├── pyproject.toml                       # Editable package `qclab` & reproducible dependencies
├── docs/
│   ├── ROADMAP.md                       # Full curriculum (M01–M05), bibliography & flagship projects
│   └── CONVENTIONS.md                   # Endianness bridge (qclab vs Qiskit), signs & metrics
├── notes/
│   ├── common/                          # LaTeX style (`qc_notes.sty`, `qc_macros.sty` — Quantum Turquoise)
│   └── 00_Fase0_Convenciones_y_Visualizacion/
├── src/qclab/                           # Reusable Python engine & unified visualization (`viz.py`)
├── tests/                               # Physical-invariant Quantum TDD test suites (`pytest`)
├── 01_foundations_and_open_systems/     # SU(2)->SO(3), Bloch ball, Kraus/Choi, tomography, dynamic teleportation
├── 02_canonical_algorithms/             # Oracles, Grover in SO(2), QFT, QPE, Trotter-Suzuki
├── 03_variational_and_nisq/             # Jordan-Wigner, VQE, QAOA, ZNE & readout mitigation
├── 04_quantum_machine_learning/         # Quantum kernels, Fourier PQC theory, QNG & Barren Plateaus
├── 05_error_correction/                 # Stabilizers in F_2^{2n}, Shor/Steane, surface codes (Stim)
├── projects/                            # 4 capstone research projects
├── workshops/                           # Outreach decks (Verano STEM UDLAP 2026)
└── legacy/                              # Archived exploratory notebooks prior to refactor
```

---

## Quickstart

```bash
git clone https://github.com/AngelGab3/Quantum-Computing.git
cd Quantum-Computing

python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"

# Run physical-invariant test suite
pytest -v
```

For full curriculum details, bibliography, and mathematical conventions, see [`docs/ROADMAP.md`](docs/ROADMAP.md) and [`docs/CONVENTIONS.md`](docs/CONVENTIONS.md).

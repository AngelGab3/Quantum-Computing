<div align="center">

# Computación Cuántica (`qclab`)
### *Del Rigor Físico-Matemático y Motores Tensoriales Propios a la Realidad NISQ y QML*

[![Autor](https://img.shields.io/badge/Autor-Gabriel_Velázquez-007F8C?style=for-the-badge&logo=github&logoColor=white)](https://github.com/AngelGab3)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Qiskit](https://img.shields.io/badge/Qiskit-1.x%2F2.x-6929C4?style=for-the-badge&logo=qiskit&logoColor=white)](https://qiskit.org/)
[![PennyLane](https://img.shields.io/badge/PennyLane-QML-007F8C?style=for-the-badge)](https://pennylane.ai/)
[![Cirq](https://img.shields.io/badge/Google_Cirq-Stim-4285F4?style=for-the-badge&logo=google&logoColor=white)](https://quantumai.google/cirq)
[![Licencia](https://img.shields.io/badge/Licencia-MIT-yellow?style=for-the-badge)](LICENSE)

**Language / Idioma:** [English](README.md) &nbsp;|&nbsp; [Español (Actual)](README.es.md)

</div>

---

## Filosofía: La «Tríada de Rigor» y *Gánate la Abstracción*

Este repositorio documenta un programa personal de estudio e investigación en computación cuántica, información cuántica y *Quantum Machine Learning*. Cada unidad sigue un ciclo de tres tiempos:

1. **Obstrucción y Formalismo (`notes/`):** Notas en LaTeX diseñadas bajo descubrimiento guiado (*quiebre conceptual* antes de introducir la definición formal).
2. **Motor Propio (`src/qclab/` + `tests/` — *Quantum TDD*):** El álgebra lineal, los canales cuánticos abiertos y las métricas geométricas se implementan desde cero en `NumPy`/`SciPy` y se validan contra invariantes físicos (`pytest`) *antes* de usar funciones equivalentes de alto nivel.
3. **Ingeniería en SDK Moderno y Realidad NISQ:**
   - **Qiskit 1.x/2.x:** Circuitos, Primitives (`SamplerV2`, `EstimatorV2`), transpilación con `PassManager`, circuitos dinámicos (`if_test`) y ruido $T_1/T_2$.
   - **PennyLane:** Programación cuántica diferenciable, regla *parameter-shift* y *Quantum Natural Gradient* (métrica de Fubini-Study).
   - **Cirq y Stim:** Validación cruzada algorítmica y simulación de códigos estabilizadores/superficie.

---

## Arquitectura del Repositorio

```text
Quantum-Computing/
├── pyproject.toml                       # Paquete editable `qclab` y dependencias reproducibles
├── docs/
│   ├── ROADMAP.md                       # Currículo completo (M01–M05), bibliografía y proyectos insignia
│   └── CONVENTIONS.md                   # Puente de endianness (qclab vs Qiskit), signos y métricas
├── notes/
│   ├── common/                          # Estilo LaTeX (`qc_notes.sty`, `qc_macros.sty` — Turquesa Cuántico)
│   └── 00_Fase0_Convenciones_y_Visualizacion/
├── src/qclab/                           # Librería reutilizable y sistema visual unificado (`viz.py`)
├── tests/                               # Suite Quantum TDD de invariantes físicos (`pytest`)
├── 01_foundations_and_open_systems/     # SU(2)->SO(3), bola de Bloch, Kraus/Choi, tomografía, teleportación
├── 02_canonical_algorithms/             # Oráculos, Grover en SO(2), QFT, QPE, Trotter-Suzuki
├── 03_variational_and_nisq/             # Jordan-Wigner, VQE, QAOA, ZNE y mitigación de lectura
├── 04_quantum_machine_learning/         # Kernels cuánticos, teoría de Fourier de PQCs, QNG y Barren Plateaus
├── 05_error_correction/                 # Estabilizadores en F_2^{2n}, Shor/Steane, código de superficie (Stim)
├── projects/                            # 4 proyectos integradores de investigación
├── workshops/                           # Diapositivas de divulgación (Verano STEM UDLAP 2026)
└── legacy/                              # Notebooks exploratorios iniciales previos a la reestructuración
```

---

## Inicio Rápido

```bash
git clone https://github.com/AngelGab3/Quantum-Computing.git
cd Quantum-Computing

python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"

# Ejecutar pruebas de invariantes físicos
pytest -v
```

Consulta [`docs/ROADMAP.md`](docs/ROADMAP.md) y [`docs/CONVENTIONS.md`](docs/CONVENTIONS.md) para el plan detallado, bibliografía y convenciones de signos.

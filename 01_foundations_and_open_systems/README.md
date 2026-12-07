# Módulo 01 · Fundamentos Geométricos y Sistemas Cuánticos Abiertos

- **Alcance físico-matemático:** Espacios proyectivos $\mathbb{C}P^1$, doble cubrimiento $SU(2) \to SO(3)$, bola de Bloch $\mathbb{B}^3$, operadores de densidad, traza parcial, purificación, desigualdades de Bell/CHSH, POVMs, canales CPTP (Kraus y Choi-Jamiołkowski), tomografía de estados y teleportación dinámica.
- **Stack técnico:** `qclab` (motor propio en `NumPy`/`SciPy` + `viz.py`) y **Qiskit 1.x/2.x** (`SamplerV2`, `AerSimulator`, modelos de ruido $T_1/T_2$, transpilación y circuitos dinámicos `if_test`).
- **Criterio de dominio:** Implementar en `src/qclab/` la traza parcial, las métricas de distancia/fidelidad y los canales de ruido superando la suite `pytest` de invariantes físicos antes de usar sus equivalentes en `qiskit.quantum_info`.

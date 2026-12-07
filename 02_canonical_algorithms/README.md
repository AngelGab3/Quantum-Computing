# Módulo 02 · Algoritmos Canónicos y Simulación Hamiltoniana

- **Alcance físico-matemático:** Oráculos de fase vs. bit, amplificación de amplitud (Grover como rotación en un subespacio $\mathrm{SO}(2)$), Transformada Cuántica de Fourier (QFT), estimación de fase cuántica (QPE) y descomposición de Trotter-Suzuki para evolución temporal $e^{-iHt}$.
- **Stack técnico:** `qclab` + **Qiskit** (circuitos canónicos y conteo de compuertas `ECR`/`CNOT`) y **Cirq** (prototipado algorítmico específico y validación estadística).
- **Criterio de dominio:** Reproducir espectros de energía mediante QPE y acotar empíricamente el error de Trotter $\mathcal{O}(t^2/r)$ frente a diagonalización exacta.

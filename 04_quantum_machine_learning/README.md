# Módulo 04 · Quantum Machine Learning Riguroso

- **Alcance físico-matemático:** *Feature maps* cuánticos, métodos de kernel $K(x,x') = \lvert\langle\phi(x)\vert\phi(x')\rangle\rvert^2$, teorema de expansión en series de Fourier de circuitos variacionales (*data re-uploading*), regla *parameter-shift*, **Quantum Natural Gradient** (métrica de Fubini-Study $g_{ij}$) y teoría algebraica de *Barren Plateaus* ($\dim\mathfrak{g}$).
- **Stack técnico:** `qclab` + **PennyLane** (`@qml.qnode`, diferenciación automática/parameter-shift, `qml.metric_tensor`, `QNGOptimizer`) y `qiskit-machine-learning` (cuando aplique contraste).
- **Criterio de dominio:** Derivar e implementar el *parameter-shift* y el tensor métrico de Fubini-Study en `qclab` antes de optimizar con `PennyLane`.

# MÓDULO 01: Geometría Proyectiva de un Qubit, $\SU(2)$ y Compuertas Nativas
**Sesiones:** `S04` a `S05`  
**Objetivo:** Traducir la equivalencia de fase global $\ket{\psi} \sim e^{i\gamma}\ket{\psi}$ en la geometría proyectiva $\CP^1 \cong S^2$ (esfera de Bloch), construir el álgebra de Pauli y demostrar el doble cubrimiento $\SU(2) \to \SO(3)$ y la compilación exacta de un qubit mediante descomposición ZYZ.

---

## Hilo Conductor («La Necesidad Crea la Herramienta»)

1. **S04 — Espacio Proyectivo $\CP^1$, Fibración de Hopf y Esfera de Bloch:** Eliminamos la fase global no observable de $S^3 \subset \C^2$ para descubrir la esfera $S^2$ y la parametrización $(\theta, \varphi) \mapsto \cos(\theta/2)\ket{0} + e^{i\varphi}\sin(\theta/2)\ket{1}$.
2. **S05 — Álgebra de Pauli, Doble Cubrimiento $\SU(2) \to \SO(3)$ y Compuertas Nativas:** Construimos las rotaciones $R_{\hat{n}}(\theta) = \exp(-i\frac{\theta}{2}\hat{n}\cdot\vecpauli)$, explicamos el signo de espín $1/2$ bajo giro de $2\pi$, y compilamos unitarios arbitrarios a la base nativa $\{R_z(\theta), \sqrt{X}, X\}$ antes de invocar al transpilador de Qiskit.

---

## Estado de Entregables

| Sesión | Tema | Lectura | Tarea | Lab | Estado |
| :---: | :--- | :---: | :---: | :---: | :---: |
| **S04** | [Espacio Proyectivo $\CP^1$ y Esfera de Bloch](Sesion_04_Espacio_Proyectivo_CP1_y_Esfera_de_Bloch/) | Pendiente | Pendiente | Pendiente | En cola |
| **S05** | [Álgebra de Pauli, $\SU(2)$ y Compuertas Nativas](Sesion_05_Algebra_de_Pauli_SU2_y_Compuertas_Nativas/) | Pendiente | Pendiente | Pendiente | En cola |

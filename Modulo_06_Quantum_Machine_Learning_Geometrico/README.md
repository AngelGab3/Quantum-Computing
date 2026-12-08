# MÓDULO 06: Quantum Machine Learning Geométrico (PennyLane)
**Sesiones:** `S16` a `S18`  
**Objetivo:** Construir una comprensión matemática rigurosa de los modelos cuánticos variacionales y basados en kernel desde la geometría de espacios de Hilbert, las series de Fourier, el tensor métrico de Fubini-Study y las álgebras de Lie dinámicas.

---

## Hilo Conductor («La Necesidad Crea la Herramienta»)

1. **S16 — *Feature Maps*, Kernels Cuánticos y Concentración Exponencial:** Formulamos la inmersión $x \mapsto \rho(x)$ en espacios de Hilbert, construimos matrices de Gram $K(x,x') = \lvert\braket{\phi(x)}{\phi(x')}\rvert^2$ y diagnosticamos la concentración exponencial del kernel.
2. **S17 — Circuitos Parametrizados como Series de Fourier y *Parameter-Shift*:** Demostramos el teorema de Schuld et al. (*data re-uploading* y espectro de frecuencias) e implementamos la regla analítica *parameter-shift* en `qclab` antes de usar `PennyLane`.
3. **S18 — Métrica de Fubini-Study, *Quantum Natural Gradient* y *Barren Plateaus*:** Calculamos el tensor métrico $g_{ij}$ en $\CP^{2^n-1}$ para acelerar la optimización (`qml.QNGOptimizer`) y analizamos la varianza del gradiente mediante la dimensión del álgebra de Lie dinámica $\dim\mathfrak{g}$.

---

## Estado de Entregables

| Sesión | Tema | Lectura | Tarea | Lab | Estado |
| :---: | :--- | :---: | :---: | :---: | :---: |
| **S16** | [Feature Maps, Kernels Cuánticos y Concentración](Sesion_16_Feature_Maps_Kernels_Cuanticos_y_Concentracion/) | Pendiente | Pendiente | Pendiente | En cola |
| **S17** | [Circuitos Parametrizados, Fourier y Parameter-Shift](Sesion_17_Circuitos_Parametrizados_Fourier_y_Parameter_Shift/) | Pendiente | Pendiente | Pendiente | En cola |
| **S18** | [Métrica de Fubini-Study, Natural Gradient y Barren Plateaus](Sesion_18_Metrica_de_Fubini_Study_Natural_Gradient_y_Barren_Plateaus/) | Pendiente | Pendiente | Pendiente | En cola |

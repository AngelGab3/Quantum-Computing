# MÓDULO 00: Probabilidad Clásica, Amplitudes Complejas y Espacios de Hilbert
**Sesiones:** `S01` a `S03`  
**Objetivo:** Construir desde cero el formalismo matemático de los sistemas cuánticos finitos a partir de la imposibilidad física de cancelar rutas bajo probabilidad clásica $\ell_1$, haciendo emerger los complejos $\C$, las matrices unitarias $\U(d)$, la notación de Dirac y la evolución temporal $e^{-iHt}$.

---

## Hilo Conductor («La Necesidad Crea la Herramienta»)

* **Punto de Partida:** Probabilidad elemental (monedas, eventos independientes), vectores en $\R^2$, multiplicación básica de matrices y trigonometría. No se asume mecánica cuántica previa.
* **Progresión Acumulativa:**
  1. **S01 — De la Probabilidad Clásica a las Amplitudes Complejas:** Contrastamos el símplex estocástico $\Delta_1$ ($\|p\|_1 = 1$, matrices estocásticas de Markov) con la obstrucción de dos caminos: probamos el *Teorema de Monotonía de Rutas Estocásticas* y vemos por qué es imposible cancelar probabilidades positivas. Pasamos a amplitudes en $\ell_2(\R)$ ($\Orth(2)$, Hadamard $H$) y descubrimos su límite al buscar raíces continuas de un desfasador diagonal, haciendo emerger $\C \hookrightarrow \mathcal{M}_{2\times 2}(\R)$, $\U(1) \cong \SO(2)$, $\U(2)$ y el interferómetro de Mach-Zehnder.
  2. **S02 — Espacios de Hilbert Finitos, Dualidad de Dirac y Proyectores:** Ante sistemas de dimensión $d$, construimos el producto interno sesquilineal $\braket{\phi}{\psi}$, el espacio dual $\Hilb^*$ de covectores $\bra{\phi}$, la desigualdad de Cauchy-Schwarz, proyectores ortogonales $\ketbra{e_k}{e_k}$ y la resolución de la identidad $\sum_k \ketbra{e_k}{e_k} = I$.
  3. **S03 — Operadores Hermíticos, Teorema Espectral y Evolución Unitaria:** Conectamos observables físicos con autovalores reales ($A^\dagger = A$), demostramos la ortogonalidad de autoespacios, formalizamos la medición proyectiva de Born, la incompatibilidad vía $[A, B] \neq 0$ y la generación continua $U(t) = e^{-iHt}$ por el Teorema de Stone finito.

---

## Estado de Entregables

| Sesión | Tema | Lectura | Tarea | Lab | Estado |
| :---: | :--- | :---: | :---: | :---: | :---: |
| **S01** | [De la Probabilidad Clásica a las Amplitudes Complejas](Sesion_01_Probabilidad_a_Amplitudes_Complejas/) | `Lectura_01.pdf` | `Tarea_01.pdf` | `Lab_01.ipynb` | Publicado |
| **S02** | [Espacios de Hilbert Finitos, Dualidad de Dirac y Proyectores](Sesion_02_Espacios_de_Hilbert_Dirac_y_Dualidad/) | Pendiente | Pendiente | Pendiente | En cola |
| **S03** | [Operadores Hermíticos, Teorema Espectral y Evolución Unitaria](Sesion_03_Operadores_Espectro_y_Evolucion_Unitaria/) | Pendiente | Pendiente | Pendiente | En cola |

# Roadmap Maestro: Currículo Continuo de Computación e Información Cuántica

**Proyecto:** `Quantum-Computing` (Rama: `main`)  
**Alcance:** Documento rector del **QUÉ y CUÁNDO** — secuencia continua en cuatro etapas (`M00`–`M07`, `S01`–`S20`) más cuatro **Proyectos Insignia** (`P01`–`P04`), construida **100% desde cero** bajo avance por dominio (*mastery-based*).  
**Documentos complementarios:**
* [`GUIA_ESTILO_Y_METODOLOGIA.md`](GUIA_ESTILO_Y_METODOLOGIA.md) — **El CÓMO:** Tríada de Rigor, regla *«Gánate la Abstracción»*, estándar editorial de `Lectura / Tarea / Lab` y *Quantum TDD*.
* [`CONVENCIONES_MATEMATICAS.md`](CONVENCIONES_MATEMATICAS.md) — **El DICCIONARIO:** espacios $\ell_1$ vs $\ell_2(\mathbb{C})$, producto interno sesquilineal, puente de *endianness*, signos de rotaciones, sistemas abiertos y macros LaTeX.

---

## 1. Arquitectura General por Etapas

| Etapa | Módulos | Sesiones | Hito Autocontenido de Cierre | Proyecto Insignia |
| :---: | :---: | :---: | :--- | :---: |
| **I** | `M00`–`M02` | `S01`–`S07` | Formalismo unitario, geometría de $\mathbb{C}P^1$, entrelazamiento, CHSH y teleportación dinámica. | Base formal |
| **II** | `M03`–`M04` | `S08`–`S13` | Sistemas abiertos (Kraus/Choi), tomografía/mitigación NISQ y algoritmos canónicos + Trotter. | **P01** |
| **III** | `M05`–`M06` | `S14`–`S18` | VQE/QAOA con agrupamiento de Pauli y Quantum Machine Learning geométrico (Fourier + Fubini-Study + Lie). | **P02**, **P03**, **P04** |
| **IV** | `M07` | `S19`–`S20` | Estabilizadores en $\mathbb{F}_2^{2n}$, Shor/Steane, código de superficie y decodificación MWPM. | Cierre tolerante a fallos |

---

## 2. Etapa I — Cimientos Matemáticos, Un Qubit y Entrelazamiento (`M00`–`M02` · `S01`–`S07`)

### M00 — Probabilidad Clásica, Amplitudes Complejas y Espacios de Hilbert (`S01`–`S03`)
*Fuentes primarias:* **John Watrous** (*Understanding Quantum Information & Computation*, Cap. 1–2) + **Michael A. Nielsen & Isaac L. Chuang** (Cap. 2).

| Sesión | Pregunta Detonadora / Obstrucción | Invariante Físico-Matemático | Motor `src/qclab/` y SDK | Estado |
| :---: | :--- | :--- | :--- | :---: |
| **S01** | *¿Por qué la probabilidad clásica $\ell_1$ jamás puede producir cancelación por interferencia?* | Símplex $\Delta_1$ vs esfera $\ell_2(\mathbb{C})$; $\mathbb{C} \hookrightarrow \mathcal{M}_{2\times 2}(\mathbb{R})$; unitariedad $U^\dagger U = I$ y Mach-Zehnder. | `qclab.amplitudes` + `qclab.viz` (`pytest` Quantum TDD). | **Publicado** |
| **S02** | *¿Cómo generalizar las amplitudes a dimensión $d$ preservando dualidad y proyecciones?* | Producto interno sesquilineal $\langle\phi\vert\psi\rangle$, dual $\mathcal{H}^*$, Cauchy-Schwarz y $\sum_k \lvert e_k\rangle\langle e_k\rvert = I$. | `qclab.hilbert` (proyectores y bases ortonormales). | En cola |
| **S03** | *¿Qué distingue un observable medible de una evolución reversible continua?* | Operadores hermíticos $A^\dagger=A$, teorema espectral, regla de Born, $[A, B]\neq 0$ y $U(t) = e^{-iHt}$. | `qclab.operators` (espectro y propagador exacto). | En cola |

### M01 — Geometría Proyectiva de un Qubit y $\mathrm{SU}(2)$ (`S04`–`S05`)
*Fuentes primarias:* **Ingemar Bengtsson & Karol Życzkowski** (*Geometry of Quantum States*, Cap. 4) + **Nielsen & Chuang** (Cap. 4).

| Sesión | Pregunta Detonadora / Obstrucción | Invariante Físico-Matemático | Motor `src/qclab/` y SDK |
| :---: | :--- | :--- | :--- |
| **S04** | *¿Qué variedad geométrica queda al cocientar $S^3 \subset \mathbb{C}^2$ por la fase global $\mathrm{U}(1)$?* | Espacio proyectivo $\mathbb{C}P^1 \cong S^2$, fibración de Hopf $S^1 \hookrightarrow S^3 \to S^2$ y esfera de Bloch. | `qclab.bloch` + Qiskit `QuantumCircuit` (1 qubit). |
| **S05** | *¿Por qué girar un espinor $2\pi$ invierte su signo, y cómo se compila un unitario en silicio?* | Álgebra de Lie $\mathfrak{su}(2)$, doble cubrimiento $\mathrm{SU}(2)\to \mathrm{SO}(3)$ y descomposición Euler ZYZ a $\{R_z, \sqrt{X}, X\}$. | Compilador ZYZ en `qclab` $\to$ transpilador Qiskit. |

### M02 — Producto Tensorial, Entrelazamiento y No Localidad (`S06`–`S07`)
*Fuentes primarias:* **Nielsen & Chuang** (Cap. 2.5–2.6) + **Watrous** (*Theory of Quantum Information*, Cap. 1).

| Sesión | Pregunta Detonadora / Obstrucción | Invariante Físico-Matemático | Motor `src/qclab/` y SDK |
| :---: | :--- | :--- | :--- |
| **S06** | *¿Por qué un estado de $n$ qubits no cabe en $n$ esferas de Bloch, y dónde vive $q_0$?* | Producto tensorial $\mathcal{H}_A \otimes \mathcal{H}_B$, puente *big-endian* vs *little-endian* (Qiskit) y pares de Bell. | `qclab.tensor` + Qiskit `SamplerV2`. |
| **S07** | *¿Qué cota experimental separa el realismo local de las correlaciones cuánticas?* | Descomposición de Schmidt, desigualdad CHSH ($\lvert S\rvert \le 2$ vs $2\sqrt{2}$), no clonación y teleportación dinámica. | `qclab.entanglement` + circuitos dinámicos `if_test` en Qiskit 2.x. |

---

## 3. Etapa II — Sistemas Abiertos, NISQ y Algoritmos Canónicos (`M03`–`M04` · `S08`–`S13`)

### M03 — Sistemas Cuánticos Abiertos y Realidad NISQ (`S08`–`S10`)
*Fuentes primarias:* **John Watrous** (*The Theory of Quantum Information*, Cap. 2–4) + **Nielsen & Chuang** (Cap. 8–9) + **Bengtsson & Życzkowski** (Cap. 8–10).

| Sesión | Pregunta Detonadora / Obstrucción | Invariante Físico-Matemático | Motor `src/qclab/` y SDK |
| :---: | :--- | :--- | :--- |
| **S08** | *¿Por qué ningún ket puro puede explicar las mediciones locales de un par EPR?* | Operadores de densidad $\rho$, traza parcial $\operatorname{Tr}_B$, purificación y bola de Bloch $\mathbb{B}^3$ ($\gamma = \frac{1}{2}(1+\lVert\vec{r}\rVert^2)$). | `qclab.density` (traza parcial vía `einsum`) + `viz`. |
| **S09** | *¿Cómo describir ruidos físicos $T_1/T_2$ y mediciones imperfectas fuera de la unitariedad?* | POVMs, mapas CPTP de Kraus ($\sum E_k^\dagger E_k = I$), isomorfismo de Choi-Jamiołkowski, distancia traza y fidelidad. | `qclab.channels` + `AerSimulator` (`NoiseModel`). |
| **S10** | *¿Cómo reconstruimos $\rho$ en laboratorio y combatimos el sesgo de un chip Heavy-Hex?* | Tomografía lineal y MLE, enrutamiento SWAP, mitigación de lectura matricial y ZNE. | `qclab.tomography` + `PassManager` de Qiskit. |

### M04 — Algoritmos Canónicos y Simulación Hamiltoniana (`S11`–`S13`)
*Fuentes primarias:* **Nielsen & Chuang** (Cap. 5–6, 4.7) + **Watrous** (*Understanding Quantum Information*).

| Sesión | Pregunta Detonadora / Obstrucción | Invariante Físico-Matemático | Motor `src/qclab/` y SDK |
| :---: | :--- | :--- | :--- |
| **S11** | *¿Cómo transforma la interferencia una búsqueda desestructurada en una rotación plana?* | Oráculos reversibles, retroceso de fase (*phase kickback*) y Grover como rotación en $\mathrm{SO}(2)$. | `qclab.algorithms` + Qiskit + Cirq. |
| **S12** | *¿Cómo extraer un autovalor de fase $\theta$ cuando el circuito solo mide bits clásicos?* | Transformada Cuántica de Fourier (QFT) y Estimación de Fase Cuántica (QPE) con precisión binaria. | QFT/QPE en `qclab` + Qiskit `SamplerV2`. |
| **S13** | *¿Cómo simular $e^{-i(A+B)t}$ cuando los términos del hamiltoniano no conmutan ($[A,B]\neq 0$)?* | Fórmula producto de Lie-Trotter-Suzuki de 1.º y 2.º orden y escalado de error $\mathcal{O}(t^2/r)$. | `qclab.trotter` vs diagonalización `SciPy` + Qiskit/Cirq. |

---

## 4. Etapa III — Algoritmos Variacionales y QML Geométrico (`M05`–`M06` · `S14`–`S18`)

### M05 — Variacionales, Química y Optimización (`S14`–`S15`)
*Fuentes primarias:* **Elías F. Combarro & Samuel González-Castillo** (*A Practical Guide to QML and Quantum Optimization*, Caps. 4–6) + **Santanu Pattanayak** (*QML with Python: Using Cirq and Qiskit*).

| Sesión | Pregunta Detonadora / Obstrucción | Invariante Físico-Matemático | Motor `src/qclab/` y SDK |
| :---: | :--- | :--- | :--- |
| **S14** | *¿Cómo medir la energía $\langle H\rangle$ de una molécula si el hardware solo lee en base $Z$?* | Mapeo de Jordan-Wigner, agrupamiento *qubit-wise commuting* (QWC) y principio variacional VQE. | Estimador QWC propio $\to$ Qiskit `EstimatorV2`. |
| **S15** | *¿Qué conecta la optimización combinatoria NP-hard con la evolución adiabática?* | Hamiltoniano de Ising / QUBO, teorema adiabático discreto y paisaje variacional de QAOA. | `qclab.qaoa` + Qiskit (`SparsePauliOp`). |

### M06 — Quantum Machine Learning Geométrico (`S16`–`S18`)
*Fuentes primarias:* **Maria Schuld & Francesco Petruccione** (*Machine Learning with Quantum Computers*, 2.ª ed.) + **Combarro & González-Castillo** + Papers ancla.

| Sesión | Pregunta Detonadora / Obstrucción | Invariante Físico-Matemático | Motor `src/qclab/` y SDK |
| :---: | :--- | :--- | :--- |
| **S16** | *¿Cuándo un mapa de características cuántico es realmente intratable y cuándo colapsa su kernel?* | Matriz de Gram $K(x,x')=\lvert\langle\phi(x)\vert\phi(x')\rangle\rvert^2$, QSVM y concentración exponencial del kernel. | `qclab.kernels` + PennyLane / `qiskit-machine-learning`. |
| **S17** | *¿Qué funciones puede representar exactamente un circuito variacional, y cómo derivarlo en hardware?* | Teorema de Fourier de PQCs (*Schuld, Sweke & Meyer, 2021*) y regla *parameter-shift*. | `qclab.autodiff` $\to$ PennyLane (`@qml.qnode`). |
| **S18** | *¿Por qué el gradiente ordinario falla en variedades curvas $\mathbb{C}P^{2^n-1}$ y se desvanece al escalar?* | Métrica de Fubini-Study $g_{ij}$ (*Stokes et al., 2020*), QNG y álgebra de Lie dinámica $\dim\mathfrak{g}$ (*Ragone et al., 2024*). | `qclab.metrics` $\to$ `qml.metric_tensor` / `QNGOptimizer`. |

---

## 5. Etapa IV — Estabilizadores, Superficie y Proyectos Insignia (`M07` · `S19`–`S20` + `P01`–`P04`)

### M07 — Formalismo Estabilizador y Corrección de Errores (`S19`–`S20`)
*Fuentes primarias:* **Nielsen & Chuang** (Cap. 10) + **Watrous** (*Understanding Quantum Information*, Unidad sobre QEC).

| Sesión | Pregunta Detonadora / Obstrucción | Invariante Físico-Matemático | Motor `src/qclab/` y SDK |
| :---: | :--- | :--- | :--- |
| **S19** | *¿Cómo corregir un continuo de errores analógicos si la medición cuántica colapsa el estado?* | Discretización de errores en base Pauli, representación simpléctica en $\mathbb{F}_2^{2n}$ y códigos de Shor/Steane. | `qclab.stabilizers` (aritmética $\mathbb{F}_2$) + Cirq. |
| **S20** | *¿A partir de qué tasa de error físico el tamaño del código empieza a ayudar en vez de estorbar?* | Código de superficie planar, grafos de síndrome, umbral de tolerancia a fallos y decodificación MWPM. | `Stim` + `PyMatching`. |

### Proyectos Insignia (`Proyectos_Insignia/`)
1. **P01:** *Benchmark de Tomografía y Mitigación de Errores en Topologías Heavy-Hex* (`M00–M03`).
2. **P02:** *Transición de Fase Cuántica en el Modelo de Ising Transverso 1D: Exacto vs. Trotter vs. VQE + QNG* (`M04–M06`).
3. **P03:** *Anatomía de Kernels Cuánticos y Espectro de Fourier en Circuitos Variacionales* (`M06`).
4. **P04:** *Redes Cuánticas Equivariantes frente a Barren Plateaus vía Álgebras de Lie Dinámicas* (`M01 + M06`).

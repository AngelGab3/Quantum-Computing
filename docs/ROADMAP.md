# Roadmap de Estudio e Investigación (`Quantum-Computing`)

## 1. Filosofía: La «Tríada de Rigor» y la Regla «Gánate la Abstracción»

Este repositorio sigue una progresión estricta basada en dominio conceptual (*mastery-based*) bajo dos principios metodológicos:

1. **La Tríada de Rigor** en cada bloque temático:
   - **Capa 1 · Obstrucción y Formalismo (`notes/*.pdf`):** Ninguna definición se introduce como axioma arbitrario. Cada tema inicia con un cálculo o experimento mental que quiebra la intuición previa, guiando al descubrimiento del formalismo en LaTeX.
   - **Capa 2 · Motor Propio (`src/qclab/` + `tests/` — *Quantum TDD*):** Antes de llamar a una primitiva de alto nivel del SDK, se implementa el núcleo matemático en Python/NumPy/SciPy y se valida mediante pruebas unitarias sobre **invariantes físicos** (hermiticidad, traza unitaria, positividad completa, regla *parameter-shift*, etc.).
   - **Capa 3 · Ingeniería en SDK Moderno y Realidad NISQ (`Lab_XX.ipynb`):** Se traduce el algoritmo a ecosistemas modernos evaluando profundidad de compuertas nativas, conectividad y ruido realista.

2. **Rol de cada SDK en el programa:**
   - **Qiskit 1.x/2.x (`qiskit`, `qiskit-aer`, `qiskit-ibm-runtime`):** Motor principal para circuitos, Primitives (`SamplerV2`, `EstimatorV2`), transpilación con `PassManager`, ruido NISQ ($T_1, T_2$, despolarización), circuitos dinámicos (`if_test`) y ejecución en hardware IBM.
   - **PennyLane (`pennylane`):** Motor principal para QML diferenciable (`@qml.qnode`), regla *parameter-shift*, tensores métricos (`qml.metric_tensor`) y *Quantum Natural Gradient*.
   - **Cirq y Stim (`cirq`, `stim`, `pymatching`):** Reservados para algoritmos específicos, validación cruzada de convenciones y simulación Clifford a gran escala en corrección de errores cuánticos.

---

## 2. Secuencia Curricular

### Fase 0 · Cimientos, Convenciones y Sistema Visual
- **Notas:** `notes/00_Fase0_Convenciones_y_Visualizacion/Notas_00_Convenciones_y_Visualizacion.pdf`
- **Código:** `src/qclab/viz.py` + `tests/test_phase0_viz.py` + `01_foundations_and_open_systems/Lab_00_Identidad_Visual_Cuantica.ipynb`
- **Objetivos de dominio:**
  - Dominar el puente dual *big-endian* (`qclab`/Cirq/PennyLane) $\leftrightarrow$ *little-endian* (Qiskit).
  - Construir un visualizador propio de matrices de densidad con magnitud y fase ($\arg \rho_{jk}$), bola de Bloch $\mathbb{B}^3$ para estados puros y mixtos, y bandas binomiales de convergencia por *shots*.

### Módulo 01 · Fundamentos Geométricos y Sistemas Cuánticos Abiertos (`01_foundations_and_open_systems/`)
- **U1.1 — Geometría de $\mathbb{C}P^1$ y $SU(2) \to SO(3)$:** Espinores, doble cubrimiento, descomposición ZYZ / Euler y puertas nativas de IBM ($\{R_z, \sqrt{X}, X\}$).
- **U1.2 — Quiebre de los Kets Puros y Operadores de Densidad:** Traza parcial en `einsum`, descomposición de Schmidt, purificación y desigualdad de Bell/CHSH.
- **U1.3 — Mediciones Generalizadas y Canales CPTP:** POVMs, operadores de Kraus, isomorfismo de Choi-Jamiołkowski, relajación térmica ($T_1/T_2$), distancia traza y fidelidad de Uhlmann-Jozsa.
- **U1.4 — Tomografía y Circuitos Dinámicos:** Reconstrucción lineal y por máxima verosimilitud (MLE), y teleportación con `if_test` en Qiskit 2.x.

### Módulo 02 · Algoritmos Canónicos y Simulación Hamiltoniana (`02_canonical_algorithms/`)
- **U2.1 — Oráculos y Amplificación de Amplitud:** Deutsch-Jozsa, Bernstein-Vazirani y Grover interpretado geométricamente como rotación en el plano $\mathrm{span}\{\ket{w}, \ket{s_\perp}\}$ ($SO(2)$).
- **U2.2 — Fourier y Fase:** QFT, estimación de fase cuántica (QPE) y análisis de resolución espectral.
- **U2.3 — Dinámica Hamiltoniana:** Fórmula producto de Lie-Trotter-Suzuki, conteo de compuertas de 2 qubits y cota empírica del error de discretización.

### Módulo 03 · Algoritmos Variacionales y Realidad NISQ (`03_variational_and_nisq/`)
- **U3.1 — De Fermiones a Espines:** Transformaciones de Jordan-Wigner y Bravyi-Kitaev, `SparsePauliOp`.
- **U3.2 — Estimación de Observables y VQE:** Agrupamiento *qubit-wise commuting* (QWC) implementado a mano vs. `EstimatorV2`; paisajes de energía para $H_2$ y cadenas de espines.
- **U3.3 — Optimización Combinatoria (QAOA) y Mitigación de Errores:** Formulación QUBO/Ising, enrutamiento con `PassManager`, mitigación de lectura matricial y *Zero-Noise Extrapolation* (ZNE).

### Módulo 04 · Quantum Machine Learning Riguroso (`04_quantum_machine_learning/`)
- **U4.1 — Mapas de Características y Kernels Cuánticos:** Geometría de *feature maps*, matriz de Gram $K(x,x') = \lvert\langle\phi(x)\vert\phi(x')\rangle\rvert^2$, QSVM y concentración exponencial.
- **U4.2 — Expresividad de Fourier y Diferenciación:** Teorema de Schuld et al. (*data re-uploading* como serie de Fourier truncada) y regla *parameter-shift* implementada desde cero.
- **U4.3 — Geometría de Información Cuántica:** Tensor métrico de Fubini-Study / Quantum Fisher Information en `qclab` $\to$ `qml.QNGOptimizer`.
- **U4.4 — Entrenabilidad y Barren Plateaus:** Varianza del gradiente, ruido vs. expresividad y teoría de álgebras de Lie dinámicas ($\dim\mathfrak{g}$).

### Módulo 05 · Códigos Estabilizadores y Corrección de Errores (`05_error_correction/`)
- **U5.1 — Formalismo Estabilizador y Espacio Simpléctico:** Grupo de Pauli $G_n$, representación binaria en $\mathbb{F}_2^{2n}$ y forma simpléctica de conmutación.
- **U5.2 — Códigos Clásicos-Cuánticos:** Repetición, Shor $[[9,1,3]]$ y Steane $[[7,1,3]]$ con extracción de síndrome.
- **U5.3 — Código de Superficie a Escala:** Simulación en `Stim` + decodificación MWPM en `PyMatching` para estimar el umbral físico-lógico.

---

## 3. Proyectos Insignia (`projects/`)

| # | Proyecto | Módulos Integrados | Entregable Principal |
| :-: | :--- | :--- | :--- |
| **P1** | **Tomografía y Mitigación de Errores en Topologías Heavy-Hex** | M01 + M03 | Comparativa `qclab` (Kraus/Lindblad) vs. `AerSimulator` + ZNE/mitigación de lectura en estados GHZ y W. |
| **P2** | **Transición de Fase Cuántica en el Modelo de Ising Transverso 1D** | M02 + M03 + M04 | Exacto (`SciPy`) vs. Trotter vs. VQE con *Quantum Natural Gradient* alrededor del punto crítico $h/J=1$. |
| **P3** | **Anatomía de Kernels Cuánticos y Espectro de Fourier** | M04 | Reconstrucción de espectros de Fourier por *re-uploading* y diagnóstico de concentración de kernel. |
| **P4** | **Redes Cuánticas Equivariantes frente a Barren Plateaus** | M04 + Simetría | PQCs equivariantes bajo $S_n / C_n / SU(2)$ y análisis de $\dim\mathfrak{g}$ contra circuitos genéricos. |

---

## 4. Bibliografía Estructural

### Columna Vertebral Físico-Matemática
- **Michael A. Nielsen & Isaac L. Chuang**, *Quantum Computation and Quantum Information* (Cambridge University Press) — Circuitos, algoritmos canónicos, sistemas abiertos y estabilizadores.
- **John Watrous**, *The Theory of Quantum Information* + curso *Understanding Quantum Information & Computation* (IBM Quantum Learning) — Canales CPTP, isomorfismo de Choi y normas operacionales.
- **Ingemar Bengtsson & Karol Życzkowski**, *Geometry of Quantum States* (Cambridge University Press) — $\mathbb{C}P^n$, esfera de Bloch, métricas de Fubini-Study y Bures.

### Quantum Machine Learning y Variacionales
- **Maria Schuld & Francesco Petruccione**, *Machine Learning with Quantum Computers* (2ª ed., Springer, 2021) — Kernels cuánticos, series de Fourier de PQCs, *parameter-shift* y entrenabilidad.
- **Elías F. Combarro & Samuel González-Castillo**, *A Practical Guide to Quantum Machine Learning and Quantum Optimization* (Packt, 2023) — VQE, QAOA, QSVM y QNNs (adaptando código legado a Qiskit Primitives V2 y PennyLane).
- **Santanu Pattanayak**, *Quantum Machine Learning with Python: Using Cirq from Google Research and IBM Qiskit* (Apress) — Referencia cruzada Qiskit/Cirq para QUBO, VQE y QAOA.

### Papers Ancla
- **Schuld, Sweke & Meyer (2021)**, *"Effect of data encoding on the expressive power of variational quantum-machine-learning models"*, *Phys. Rev. A* 103, 032430.
- **Stokes, Izaac, Killoran & Carleo (2020)**, *"Quantum Natural Gradient"*, *Quantum* 4, 269.
- **Larocca et al. (2022) / Ragone et al. (2024)**, *"A Lie Algebraic Theory of Barren Plateaus"*, *Nature Communications*.

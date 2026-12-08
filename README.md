# Computación e Información Cuántica

<div align="center">
  <img src="assets/hero_banner.png" alt="Computación e Información Cuántica — De Amplitudes Complejas a Hardware NISQ y QML Geométrico" width="100%">
  <br>
  <p><i>"Comprender la obstrucción clásica antes del postulado; escribir el formalismo y el código como compresión de una geometría ya dominada."</i></p>
</div>

## Filosofía y Especificaciones

Programa abierto y progresivo de estudio e investigación en física cuántica, computación cuántica, algoritmos variacionales, *Quantum Machine Learning* geométrico y corrección de errores cuánticos, construido **100% desde cero** y regido por dominio conceptual (*mastery-based*). Cada sesión sigue la **Tríada de Rigor** (`Obstrucción en papel -> Motor propio en src/qclab/ con Quantum TDD -> Ingeniería en SDK moderno y realidad NISQ`) bajo la regla **«Gánate la Abstracción»**.

* **Arquitectura Co-localizada:** Cada sesión reúne en su carpeta (`Modulo_XX/Sesion_YY/`) la monografía en LaTeX (`Lectura_YY.pdf`), los problemas calibrados (`Tarea_YY.pdf`) y el laboratorio experimental (`Lab_YY.ipynb`), respaldados por pruebas de invariantes físicos (`tests/`).
* **Estructura Curricular:** 4 etapas continuas (`M00`–`M07`, `S01`–`S20`) + **4 Proyectos Insignia** (`P01`–`P04`), desde probabilidad clásica $\ell_1$ hasta códigos de superficie y QML equivariante.
* **Paleta Editorial:** Papel cálido `#FBF8F1`, tinta `#1A1A1A`, acentos **Turquesa Cuántico** `#007F8C` y `#1B365D` (lectura sin fatiga visual).
* **Entorno Técnico:** LaTeX (`pdflatex`, `tcolorbox`, TikZ), Python (`NumPy`, `SciPy`, `Matplotlib`, `pytest`), **Qiskit 2.x** (circuitos, `SamplerV2`/`EstimatorV2`, `PassManager`, ruido NISQ), **PennyLane** (QML diferenciable y QNG) y **Cirq / Stim** (estabilizadores).

---

## Documentación Rectora

| Documento | Función | Alcance |
| :--- | :--- | :--- |
| [`ROADMAP_MAESTRO.md`](ROADMAP_MAESTRO.md) | **El QUÉ y CUÁNDO** | Secuencia continua en 4 etapas (`M00`–`M07`, `S01`–`S20`), proyectos `P01`–`P04` y bibliografía estructural. |
| [`GUIA_ESTILO_Y_METODOLOGIA.md`](GUIA_ESTILO_Y_METODOLOGIA.md) | **El CÓMO** | Tríada de Rigor, regla *«Gánate la Abstracción»*, protocolo `Día +1/+3/+5` y estándar `60/25/15` / `80/20`. |
| [`CONVENCIONES_MATEMATICAS.md`](CONVENCIONES_MATEMATICAS.md) | **El DICCIONARIO** | Normas $\ell_1$ vs $\ell_2(\mathbb{C})$, producto interno de Dirac, *endianness* dual (`qclab` vs Qiskit), Pauli, Kraus y macros LaTeX. |

---

## Galería y Sistema Editorial

### Lectura Autónoma, Problemas Calibrados y Visualización `qclab.viz`

Las lecturas semanales (`Common/qc_notes.sty`) unifican obstrucciones experimentales (`discoverybox`), teoremas completos y diagramas TikZ sobre papel cálido; las tareas (`problembox`) integran calibración metacognitiva (`Confianza: [1 · 2 · 3]`) bajo distribución `60% tema actual / 25% síntesis / 15% cómputo`; y el módulo `src/qclab/viz.py` reproduce la misma identidad Turquesa Cuántico en Python.

<table align="center">
  <tr>
    <th width="50%">Lectura 01 · Obstrucción, TikZ y Teoremas</th>
    <th width="50%">Tarea 01 · Problemas con Calibración</th>
  </tr>
  <tr>
    <td width="50%"><img src="assets/lectura01_interferencia.png" alt="Lectura 01 Interferencia y TikZ"></td>
    <td width="50%"><img src="assets/tarea01_calibrada.png" alt="Tarea 01 Calibrada"></td>
  </tr>
</table>

<p align="center">
  <img src="assets/lab01_sistema_visual.png" alt="Sistema Visual qclab.viz — Símplex Clásico vs Amplitudes y Franjas de Mach-Zehnder" width="92%">
</p>

---

## Arquitectura Curricular

### Punto de Partida y Ritmo por Dominio

El programa parte exclusivamente de probabilidad elemental (monedas y conteos), vectores en $\mathbb{R}^2$, multiplicación matricial básica y trigonometría. No asume mecánica cuántica ni álgebra de Dirac previa: los números complejos, el grupo unitario $\mathrm{U}(d)$, la esfera de Bloch $\mathbb{C}P^1$, el entrelazamiento, los operadores de densidad y las métricas de información cuántica se deducen internamente a partir de las obstrucciones que los vuelven inevitables.

### Mapa Modular Completo (Etapas I–IV)

| Etapa | Módulo | Sesiones | Dominio Temático | Invariantes y Objetos Centrales |
| :---: | :---: | :---: | :--- | :--- |
| **I** | **M00** | `S01–S03` | Probabilidad, Complejos y Hilbert | Símplex $\Delta_1$ vs $\ell_2(\mathbb{C})$, $\mathbb{C} \hookrightarrow \mathcal{M}_{2\times 2}(\mathbb{R})$, $\mathrm{U}(d)$, Dirac, Born y $e^{-iHt}$ |
| **I** | **M01** | `S04–S05` | Geometría de un Qubit y $\mathrm{SU}(2)$ | Proyectivo $\mathbb{C}P^1 \cong S^2$, fibración de Hopf, $\mathrm{SU}(2)\to\mathrm{SO}(3)$ y descomposición ZYZ |
| **I** | **M02** | `S06–S07` | Entrelazamiento y No Localidad | Producto tensorial $\mathcal{H}_A \otimes \mathcal{H}_B$, *endianness* dual, Schmidt, CHSH y teleportación `if_test` |
| **II** | **M03** | `S08–S10` | Sistemas Abiertos y Hardware NISQ | Densidad $\rho$, $\operatorname{Tr}_B$, bola $\mathbb{B}^3$, Kraus/Choi, $T_1/T_2$, tomografía y ZNE |
| **II** | **M04** | `S11–S13` | Algoritmos Canónicos y Hamiltonianos | Oráculos, *phase kickback*, Grover en $\mathrm{SO}(2)$, QFT, QPE y Trotter-Suzuki |
| **III** | **M05** | `S14–S15` | Variacionales, Química y Optimización | Jordan-Wigner, agrupamiento QWC vs `EstimatorV2`, VQE y QAOA sobre Ising/QUBO |
| **III** | **M06** | `S16–S18` | *Quantum Machine Learning* Geométrico | Kernels cuánticos, series de Fourier de PQCs, *parameter-shift*, Fubini-Study $g_{ij}$ y $\dim\mathfrak{g}$ |
| **IV** | **M07** | `S19–S20` | Estabilizadores y Corrección de Errores | Grupo de Pauli en $\mathbb{F}_2^{2n}$, Shor/Steane, código de superficie (`Stim`) y MWPM (`PyMatching`) |
| **I–IV** | **P01–P04** | `Proyectos` | **Proyectos Insignia de Investigación** | Tomografía Heavy-Hex, Ising Transverso (Exacto/Trotter/VQE+QNG), Fourier PQC y QML Equivariante |

---

## Estado Actual de Sesiones en el Repositorio

La estructura mantiene exactamente **2 niveles de profundidad** para los estilos compartidos en `Common/` (`../../Common/`):

| Módulo | Sesión | Tema Central | Carpeta | Estado |
| :--- | :---: | :--- | :--- | :---: |
| [**Módulo 00**](Modulo_00_Probabilidad_Complejos_y_Hilbert/README.md) | `S01` | De la Probabilidad Clásica a las Amplitudes Complejas | [`Sesion_01`](Modulo_00_Probabilidad_Complejos_y_Hilbert/Sesion_01_Probabilidad_a_Amplitudes_Complejas) | **Publicado** |
| [**Módulo 00**](Modulo_00_Probabilidad_Complejos_y_Hilbert/README.md) | `S02` | Espacios de Hilbert Finitos, Dualidad de Dirac y Proyectores | [`Sesion_02`](Modulo_00_Probabilidad_Complejos_y_Hilbert/Sesion_02_Espacios_de_Hilbert_Dirac_y_Dualidad) | En preparación |
| [**Módulo 00**](Modulo_00_Probabilidad_Complejos_y_Hilbert/README.md) | `S03` | Operadores Hermíticos, Teorema Espectral y Evolución Unitaria | [`Sesion_03`](Modulo_00_Probabilidad_Complejos_y_Hilbert/Sesion_03_Operadores_Espectro_y_Evolucion_Unitaria) | En preparación |
| [**Módulo 01**](Modulo_01_Geometria_de_un_Qubit_y_SU2/README.md) | `S04–S05` | Espacio Proyectivo $\mathbb{C}P^1$, Bloch, Pauli y Compuertas Nativas | [`Modulo_01`](Modulo_01_Geometria_de_un_Qubit_y_SU2) | En preparación |
| [**Módulo 02**](Modulo_02_Entrelazamiento_y_No_Localidad/README.md) | `S06–S07` | Producto Tensorial, Endianness, Schmidt, CHSH y Teleportación | [`Modulo_02`](Modulo_02_Entrelazamiento_y_No_Localidad) | En preparación |
| [**Módulo 03**](Modulo_03_Sistemas_Abiertos_y_Hardware_NISQ/README.md) | `S08–S10` | Operadores de Densidad, Kraus/Choi, Tomografía y Mitigación NISQ | [`Modulo_03`](Modulo_03_Sistemas_Abiertos_y_Hardware_NISQ) | En preparación |
| [**Módulo 04**](Modulo_04_Algoritmos_Canonicos_y_Hamiltonianos/README.md) | `S11–S13` | Oráculos, Grover, QFT, QPE y Dinámica Trotter-Suzuki | [`Modulo_04`](Modulo_04_Algoritmos_Canonicos_y_Hamiltonianos) | En preparación |
| [**Módulo 05**](Modulo_05_Variacionales_Quimica_y_Optimizacion/README.md) | `S14–S15` | Jordan-Wigner, Agrupamiento de Pauli, VQE y QAOA | [`Modulo_05`](Modulo_05_Variacionales_Quimica_y_Optimizacion) | En preparación |
| [**Módulo 06**](Modulo_06_Quantum_Machine_Learning_Geometrico/README.md) | `S16–S18` | Kernels Cuánticos, Fourier de PQCs, Fubini-Study y *Barren Plateaus* | [`Modulo_06`](Modulo_06_Quantum_Machine_Learning_Geometrico) | En preparación |
| [**Módulo 07**](Modulo_07_Estabilizadores_y_Correccion_de_Errores/README.md) | `S19–S20` | Estabilizadores en $\mathbb{F}_2^{2n}$, Shor/Steane y Código de Superficie | [`Modulo_07`](Modulo_07_Estabilizadores_y_Correccion_de_Errores) | En preparación |
| [**Proyectos**](Proyectos_Insignia/README.md) | `P01–P04` | Proyectos Integradores de Investigación | [`Proyectos_Insignia`](Proyectos_Insignia) | En preparación |

---

## Bibliografía Estructural

| Etapa | Obra o Artículo de Referencia | Función en el Programa |
| :--- | :--- | :--- |
| **I · Fundamentos** | **Michael A. Nielsen & Isaac L. Chuang**, *Quantum Computation and Quantum Information* | Circuitos, algoritmos canónicos (Grover, QFT, QPE), canales cuánticos y estabilizadores. |
| **I–II · Teoría Formal** | **John Watrous**, *The Theory of Quantum Information* / *Understanding Quantum Information* | Formalismo riguroso de canales CPTP, isomorfismo de Choi y normas operacionales. |
| **I–III · Geometría** | **Ingemar Bengtsson & Karol Życzkowski**, *Geometry of Quantum States* | $\mathbb{C}P^n$, esfera y bola de Bloch, métricas de Fubini-Study y Bures. |
| **III · QML Teórico** | **Maria Schuld & Francesco Petruccione**, *Machine Learning with Quantum Computers* | Kernels en espacios de Hilbert, expansión de Fourier de PQCs y *parameter-shift*. |
| **III · QML Práctico** | **Elías F. Combarro & Samuel González-Castillo**, *A Practical Guide to QML and Quantum Optimization* | Implementación de VQE, QAOA, QSVM y QNNs adaptada a Qiskit 2.x y PennyLane. |
| **III · Qiskit & Cirq** | **Santanu Pattanayak**, *Quantum Machine Learning with Python: Using Cirq and IBM Qiskit* | Referencia cruzada Qiskit/Cirq para QUBO, Ising y algoritmos variacionales. |
| **III · Papers Ancla** | **Schuld et al. (2021)**; **Stokes et al. (2020)**; **Ragone et al. (2024)** | Expresividad de Fourier, *Quantum Natural Gradient* y teoría algebraica de *Barren Plateaus* ($\dim\mathfrak{g}$). |

---

## Estructura del Repositorio y Uso

```text
Quantum-Computing/
├── ROADMAP_MAESTRO.md                # Currículo continuo en 4 etapas (M00–M07, P01–P04)
├── GUIA_ESTILO_Y_METODOLOGIA.md      # Tríada de Rigor, Quantum TDD y estándar editorial
├── CONVENCIONES_MATEMATICAS.md       # Normas, Dirac, endianness dual y macros LaTeX
├── pyproject.toml                    # Paquete editable `qclab` y dependencias
├── assets/                           # Banner principal y capturas del sistema editorial
├── Common/                           # Estilos LaTeX Turquesa Cuántico y plantillas
│   ├── qc_notes.sty
│   ├── qc_macros.sty
│   └── templates/
├── src/qclab/                        # Motor propio acumulativo (viz.py, amplitudes.py, ...)
├── tests/                            # Oráculos pytest de invariantes físicos
└── Modulo_00 .. Modulo_07/           # Sesiones co-localizadas (Lectura, Tarea, Lab)
```

### Compilación y Ejecución Local

```bash
# 1. Clonar y preparar entorno editable con pruebas
git clone https://github.com/AngelGab3/Quantum-Computing.git
cd Quantum-Computing
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"

# 2. Validar invariantes físicos (Quantum TDD)
pytest -v

# 3. Compilar lectura y tarea de una sesión en doble pasada
cd Modulo_00_Probabilidad_Complejos_y_Hilbert/Sesion_01_Probabilidad_a_Amplitudes_Complejas
pdflatex Lectura_01.tex && pdflatex Lectura_01.tex
pdflatex Tarea_01.tex && pdflatex Tarea_01.tex

# 4. Abrir el laboratorio de la sesión
jupyter lab Lab_01.ipynb
```

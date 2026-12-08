# Guía de Estilo, Pedagogía y Metodología (`Quantum-Computing`)

**Proyecto:** `Quantum-Computing` (Rama: `main`)  
**Alcance:** Manual rector del **CÓMO** se diseñan, redactan, programan y verifican las sesiones del programa (`Lectura_YY.pdf`, `Tarea_YY.pdf`, `Lab_YY.ipynb`, código en `src/qclab/` y pruebas en `tests/`).

---

## 1. Principios Rectores de Aprendizaje

1. **Construcción 100% desde Cero y Cero Referencias al Futuro (*No Spoilers*):**
   - Cada sesión `k` es conceptualmente autosuficiente y se apoya **exclusivamente** en lo demostrado en las sesiones `1..k-1` según [`ROADMAP_MAESTRO.md`](ROADMAP_MAESTRO.md).
   - *Prohibido:* anticipar herramientas no construidas (*"como veremos en el módulo de VQE..."*, *"esto en realidad es una traza parcial"* antes de `S08`).
   - *Prohibido en los materiales:* meta-etiquetas escolares artificiales (*"Actividad 1"*, *"Para reflexionar"*). Todos los títulos de sección, cajas y problemas son estrictamente disciplinares (físicos, matemáticos o algorítmicos).

2. **La «Tríada de Rigor» y la Regla «Gánate la Abstracción»:**
   > *Ninguna definición formal aparece antes de la obstrucción que la vuelve necesaria, y ninguna función de alto nivel del SDK se usa antes de haber sentido el problema computacional que resuelve.*
   - **Capa 1 · Obstrucción y Formalismo (`Lectura_YY.pdf`):** Toda estructura (complejos, kets/bras, matrices de densidad, Fubini-Study, estabilizadores) emerge de un quiebre en papel (`discoverybox`) seguido de demostraciones completas paso a paso (`theorembox`), intuición geométrica (`intuitionbox`) y ejemplos calculados (`examplebox`).
   - **Capa 2 · Motor Propio con Fricción Cognitiva (`src/qclab/` + `tests/` — *Quantum TDD*):** El núcleo matemático de cada sesión se especifica mediante contratos estrictos (*type hints*, *docstrings* con ecuaciones y `NotImplementedError`) respaldados por una suite `pytest` que verifica **invariantes físicos** (no respuestas memorizadas).
   - **Capa 3 · Ingeniería en SDK Moderno y Realidad NISQ (`Lab_YY.ipynb`):** Una vez superada la suite de invariantes, el laboratorio experimental traduce el formalismo a **Qiskit 1.x/2.x**, **PennyLane** o **Cirq/Stim**.

---

## 2. Estándar Editorial de los Entregables por Sesión

Cada carpeta `Modulo_XX_.../Sesion_YY_.../` contiene exactamente el ecosistema autocontenido de la sesión a 2 niveles de profundidad (`../../Common/`):

| Archivo | Función y Estándar de Calidad |
| :--- | :--- |
| `Lectura_YY.tex` / `.pdf` | Monografía autónoma de estudio (~10–16 páginas) en `qc_notes.sty` con diagramas TikZ propios, deducciones completas y cero saltos lógicos. |
| `Tarea_YY.tex` / `.pdf` | Lista de problemas calibrados con protocolo `Día +1 / Día +3 / Día +5`, distribución `60% tema actual (30% visual + 30% demostración) / 25% síntesis intercalada / 15% cómputo` y marcador `Confianza: [1 · 2 · 3]`. |
| `Lab_YY.ipynb` | Notebook limpio (`nbformat=4`, cero `!pip install` ni dependencias de Colab) bajo esquema **80/20**: `80%` de infraestructura gráfica (`qclab.viz`) lista + `20%` núcleo `# TODO` precedido siempre por una celda obligatoria de **Predicción previa (antes de ejecutar)**. |

---

## 3. Identidad Editorial «Turquesa Cuántico»

Sincronizada entre `Common/qc_notes.sty`, `Common/qc_macros.sty` y `src/qclab/viz.py`:

| Token | Hex | Rol Visual |
| :--- | :--- | :--- |
| `creambg` / `CREAM_BG` | `#FBF8F1` | Papel cálido de fondo en gráficos y cajas editoriales |
| `turqacc` / `TURQ_ACC` | `#007F8C` | Turquesa profundo principal (títulos, curvas primarias, bordes y `\term{}`) |
| `turqbright` / `TURQ_BRIGHT` | `#14B8A6` | Turquesa luminoso (bandas de confianza, rellenos suaves) |
| `turqbg` / `TURQ_BG` | `#EAF7F6` | Turquesa hielo (`examplebox`, `\eqbox{}` y fondo de leyendas) |
| `navyaccent` / `NAVY_ACC` | `#1B365D` | Azul marino profundo (`intuitionbox`, problemas de síntesis, serie secundaria) |
| `roseaccent` / `ROSE_ACC` | `#C83E5B` | Carmesí (obstrucciones, ruido, coherencias con fase $\pi$) |
| `amberaccent` / `AMBER_ACC` | `#D97706` | Ámbar (referencias cruzadas de fase $+\pi/2$) |
| `blackmain` / `BLACK_MAIN` | `#1A1A1A` | Tinta principal |
| `graymuted` / `GRAY_MUTED` | `#6E777A` | Ejes auxiliares, rejillas y notas secundarias |

---

## 4. Flujo de Trabajo y Compilación

1. Toda lectura y tarea se compila en **doble pasada** con `pdflatex` desde su carpeta de sesión para resolver encabezados y referencias cruzadas.
2. En `tests/`, los módulos de prueba de **infraestructura visual** (`TestVisualSystemReady`) deben pasar siempre en verde; los módulos de **invariantes de aprendizaje** (`TestSesionYYInvariants`) comienzan fallando por `NotImplementedError` hasta que completas la implementación en `src/qclab/`.

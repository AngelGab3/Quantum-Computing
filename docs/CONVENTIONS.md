# Convenciones Físico-Matemáticas y Computacionales (`qclab`)

Este documento fija los signos, definiciones y órdenes de qubits utilizados en todo el repositorio para evitar inconsistencias entre derivaciones en papel, el paquete `qclab`, Qiskit, PennyLane y Cirq.

---

## 1. Orden Tensorial y *Endianness* (Crítico)

Existen dos convenciones opuestas para etiquetar la base computacional de $n$ qubits:

| Convención | Orden en ket | Bit menos significativo (LSB) | Ecosistema típico |
| :--- | :--- | :--- | :--- |
| **Big-Endian (Estándar físico/matemático)** | $\lvert q_0 q_1 \dots q_{n-1}\rangle$ | $q_{n-1}$ | Nielsen & Chuang, PennyLane, Cirq, **`qclab` interno** |
| **Little-Endian (Qiskit)** | $\lvert q_{n-1} \dots q_1 q_0\rangle$ | $q_0$ | IBM Qiskit (`Statevector`, `DensityMatrix`, `Operator`, bitstrings de `counts`) |

### Ejemplo concreto: $\mathrm{CNOT}$ con control $q_0$ y objetivo $q_1$
Sobre el estado producto con $q_0 = \lvert 1\rangle$ y $q_1 = \lvert 0\rangle$:
- En **big-endian** (`qclab`, Cirq, PennyLane), el estado es $\lvert q_0 q_1\rangle = \lvert 10\rangle$ (índice `2`), y $\mathrm{CNOT}_{0\to 1}\lvert 10\rangle = \lvert 11\rangle$ (índice `3`):
  $$
  \mathrm{CNOT}_{0\to 1}^{\text{big}} = \begin{pmatrix}
  1 & 0 & 0 & 0 \\
  0 & 1 & 0 & 0 \\
  0 & 0 & 0 & 1 \\
  0 & 0 & 1 & 0
  \end{pmatrix}.
  $$
- En **little-endian** (Qiskit), el mismo estado físico se escribe $\lvert q_1 q_0\rangle = \lvert 01\rangle$ (índice `1`), y $\mathrm{CNOT}_{0\to 1}\lvert 01\rangle = \lvert 11\rangle$ (índice `3`):
  $$
  \mathrm{CNOT}_{0\to 1}^{\text{Qiskit}} = \begin{pmatrix}
  1 & 0 & 0 & 0 \\
  0 & 0 & 0 & 1 \\
  0 & 0 & 1 & 0 \\
  0 & 1 & 0 & 0
  \end{pmatrix}.
  $$

**Regla del repositorio:**
1. Todas las derivaciones en `notes/` y las funciones internas de `src/qclab/` usan orden **big-endian** $\lvert q_0 q_1 \dots q_{n-1}\rangle$.
2. Al comparar o importar vectores/matrices desde Qiskit, se debe aplicar explícitamente la permutación de inversión de orden de qubits (equivalente a `Statevector.reverse_qargs()` o permutar ejes tensoriales `[n-1, ..., 0]`).

---

## 2. Base Computacional, Pauli y Rotaciones

$$
\lvert 0\rangle = \begin{pmatrix} 1 \\ 0 \end{pmatrix}, \qquad
\lvert 1\rangle = \begin{pmatrix} 0 \\ 1 \end{pmatrix}, \qquad
\lvert \pm\rangle = \frac{\lvert 0\rangle \pm \lvert 1\rangle}{\sqrt{2}}, \qquad
\lvert \pm i\rangle = \frac{\lvert 0\rangle \pm i\lvert 1\rangle}{\sqrt{2}}.
$$

Matrices de Pauli $\vec{\sigma} = (\sigma_x, \sigma_y, \sigma_z) \equiv (X, Y, Z)$:

$$
I = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}, \quad
X = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}, \quad
Y = \begin{pmatrix} 0 & -i \\ i & 0 \end{pmatrix}, \quad
Z = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}.
$$

Rotación de un ángulo $\theta \in \mathbb{R}$ alrededor de un eje unitario $\hat{n} \in S^2$:

$$
R_{\hat{n}}(\theta) = \exp\!\left(-i \frac{\theta}{2} \hat{n}\cdot\vec{\sigma}\right) = \cos\!\left(\frac{\theta}{2}\right) I - i \sin\!\left(\frac{\theta}{2}\right) (\hat{n}\cdot\vec{\sigma}).
$$

---

## 3. Operadores de Densidad y Bola de Bloch $\mathbb{B}^3$

Un estado cuántico general en $\mathcal{H} \cong \mathbb{C}^d$ se representa por un operador de densidad $\rho \in \mathcal{D}(\mathcal{H})$ tal que:
1. **Hermiticidad:** $\rho = \rho^\dagger$.
2. **Semidefinido positivo:** $\rho \succeq 0$ ($\langle\psi\rvert\rho\lvert\psi\rangle \ge 0\;\forall\lvert\psi\rangle$).
3. **Traza unitaria:** $\operatorname{Tr}(\rho) = 1$.

Para $d = 2$ (1 qubit), todo operador de densidad admite la parametrización biyectiva con la bola cerrada $\mathbb{B}^3 = \{\vec{r} \in \mathbb{R}^3 : \lVert\vec{r}\rVert \le 1\}$:

$$
\rho(\vec{r}) = \frac{1}{2}\big(I + \vec{r}\cdot\vec{\sigma}\big), \qquad r_k = \operatorname{Tr}(\rho\,\sigma_k) \quad (k \in \{x, y, z\}).
$$

La **pureza** $\gamma(\rho) = \operatorname{Tr}(\rho^2)$ satisface $\gamma(\rho) = \frac{1}{2}(1 + \lVert\vec{r}\Vert^2) \in [\frac{1}{2}, 1]$.

---

## 4. Sistemas Abiertos, Métricas y Geometría Variacional

- **Traza parcial:** Dado $\rho_{AB} \in \mathcal{D}(\mathcal{H}_A \otimes \mathcal{H}_B)$, el estado reducido $\rho_A = \operatorname{Tr}_B(\rho_{AB})$ es el único operador tal que $\operatorname{Tr}_A(\rho_A O_A) = \operatorname{Tr}_{AB}\big(\rho_{AB}(O_A \otimes I_B)\big)$ para todo observable $O_A$.
- **Representación de Kraus (Canales CPTP):** $\mathcal{E}(\rho) = \sum_k E_k \rho E_k^\dagger$, con relación de completitud $\sum_k E_k^\dagger E_k = I$.
- **Fidelidad de Uhlmann-Jozsa (convención al cuadrado, coincidente con `qiskit.quantum_info.state_fidelity`):**
  $$
  F(\rho, \sigma) = \left( \operatorname{Tr}\sqrt{\sqrt{\rho}\,\sigma\,\sqrt{\rho}} \right)^2 \in [0, 1].
  $$
  *(Advertencia: Nielsen & Chuang definen la raíz $\sqrt{F(\rho,\sigma)}$ sin el cuadrado; en `qclab` adoptamos la convención cuadrática porque para estados puros coincide directamente con el solapamiento de probabilidad $F(\lvert\psi\rangle, \lvert\phi\rangle) = \lvert\langle\psi\vert\phi\rangle\rvert^2$.)*
- **Distancia traza:** $T(\rho, \sigma) = \frac{1}{2}\lVert\rho - \sigma\rVert_1 = \frac{1}{2}\operatorname{Tr}\sqrt{(\rho - \sigma)^2} \in [0, 1]$.
- **Métrica de Fubini-Study (para estados puros parametrizados $\lvert\psi(\vec{\theta})\rangle$):**
  $$
  g_{ij}(\vec{\theta}) = \operatorname{Re}\!\left[ \langle \partial_i \psi \vert \partial_j \psi \rangle - \langle \partial_i \psi \vert \psi \rangle \langle \psi \vert \partial_j \psi \rangle \right].
  $$
  La *Quantum Fisher Information Matrix* (QFIM) para estados puros cumple $F_{ij}^Q = 4 g_{ij}$.

---

## 5. Paleta Editorial y Visual (`Turquesa Cuántico`)

Sincronizada entre `notes/common/qc_notes.sty` y `src/qclab/viz.py`:

| Token | Hex | Uso principal |
| :--- | :--- | :--- |
| `CREAM_BG` | `#FBF8F1` | Fondo papel cálido en gráficos y cajas LaTeX |
| `TURQ_ACC` | `#007F8C` | Acento turquesa profundo (títulos, curvas primarias, bordes) |
| `TURQ_BRIGHT` | `#14B8A6` | Turquesa luminoso (rellenos suaves, vectores secundarios) |
| `TURQ_BG` | `#EAF7F6` | Fondo turquesa hielo (`examplebox`, `\eqbox`, leyendas) |
| `NAVY_ACC` | `#1B365D` | Azul marino (`intuitionbox`, serie secundaria) |
| `ROSE_ACC` | `#C83E5B` | Carmesí (ruido, errores, obstrucciones) |
| `BLACK_MAIN` | `#1A1A1A` | Tinta principal de texto y ejes |
| `GRAY_MUTED` | `#6E777A` | Rejillas, notas al pie y ejes auxiliares |

# Convenciones Matemáticas y Computacionales (`Quantum-Computing`)

**Proyecto:** `Quantum-Computing` (Rama: `main`)  
**Alcance:** Diccionario único de signos, convenciones de producto interno, orden tensorial (*endianness*), operadores y macros LaTeX canónicas definidas en [`Common/qc_macros.sty`](Common/qc_macros.sty).

---

## 1. Estados Clásicos ($\ell_1$) frente a Amplitudes Cuánticas ($\ell_2$)

- **Vector de probabilidad clásica (`S01`):** $p \in \Delta_{d-1} \subset \mathbb{R}_{\ge 0}^d$ con norma $\ell_1$ unitaria:
  $$
  p_j \ge 0 \quad \forall j, \qquad \|p\|_1 = \sum_{j=0}^{d-1} p_j = 1.
  $$
  Una **matriz estocástica (por columnas)** $M \in \mathbb{R}^{d\times d}$ satisface $M_{ij} \ge 0$ y $\sum_{i=0}^{d-1} M_{ij} = 1$ para cada columna $j$, de modo que $p' = M p$ preserva $\Delta_{d-1}$.

- **Vector de amplitudes complejas (`S01`–`S02`):** $\ket{\psi} \in \mathbb{C}^d$ con norma euclidiana $\ell_2$ unitaria:
  $$
  \|\psi\|_2^2 = \sum_{j=0}^{d-1} \lvert\psi_j\rvert^2 = 1, \qquad P(j) = \lvert\psi_j\rvert^2 \quad (\text{Regla de Born}).
  $$
  Las transformaciones cerradas reversibles preservan $\ell_2$ y forman el grupo unitario $\mathrm{U}(d) = \{U \in \mathcal{M}_{d\times d}(\mathbb{C}) : U^\dagger U = I_d\}$.

---

## 2. Producto Interno de Dirac y Dualidad (`S02`–`S03`)

Adoptamos la convención físico-matemática estándar: el producto interno $\braket{\phi}{\psi}$ es **lineal en el segundo argumento** (ket) y **antilineal (conjugado) en el primero** (bra):
$$
\braket{\phi}{\psi} = \sum_{j=0}^{d-1} \phi_j^* \psi_j, \qquad \braket{\phi}{c_1\psi_1 + c_2\psi_2} = c_1\braket{\phi}{\psi_1} + c_2\braket{\phi}{\psi_2}, \qquad \braket{c\phi}{\psi} = c^*\braket{\phi}{\psi}.
$$
Todo operador $A \in \BoundedOp(\Hilb)$ posee adjunto único $A^\dagger = (A^*)^\top$ definido por $\braket{\phi}{A\psi} = \braket{A^\dagger \phi}{\psi}$.

---

## 3. Orden Tensorial y *Endianness* (`S06` en adelante)

| Convención | Orden en ket | Bit menos significativo (LSB) | Ecosistema |
| :--- | :--- | :--- | :--- |
| **Big-Endian (Estándar físico)** | $\lvert q_0 q_1 \dots q_{n-1}\rangle$ | $q_{n-1}$ | Nielsen & Chuang, PennyLane, Cirq, **`qclab` interno** |
| **Little-Endian (Qiskit)** | $\lvert q_{n-1} \dots q_1 q_0\rangle$ | $q_0$ | IBM Qiskit (`Statevector`, `DensityMatrix`, `Operator`, `counts`) |

Al traducir entre `qclab` (big-endian) y Qiskit (little-endian), se invierte explícitamente el orden de los $n$ ejes binarios de tamaño $2$ (equivalente a `Statevector.reverse_qargs()`).

---

## 4. Qubit, Matrices de Pauli y Rotaciones (`S04`–`S05`)

$$
\ket{0} = \begin{pmatrix} 1 \\ 0 \end{pmatrix}, \qquad
\ket{1} = \begin{pmatrix} 0 \\ 1 \end{pmatrix}, \qquad
\ket{\pm} = \frac{\ket{0} \pm \ket{1}}{\sqrt{2}}, \qquad
\ket{\pm i} = \frac{\ket{0} \pm i\ket{1}}{\sqrt{2}}.
$$

$$
\pauliI = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}, \quad
\pauliX = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}, \quad
\pauliY = \begin{pmatrix} 0 & -i \\ i & 0 \end{pmatrix}, \quad
\pauliZ = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}, \quad
H = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}, \quad
\Phi(\varphi) = \begin{pmatrix} 1 & 0 \\ 0 & e^{i\varphi} \end{pmatrix}.
$$

Rotación de un ángulo $\theta \in \mathbb{R}$ alrededor del eje unitario $\hat{n} \in S^2$:
$$
R_{\hat{n}}(\theta) = \exp\!\left(-i \frac{\theta}{2} \hat{n}\cdot\vecpauli\right) = \cos\!\left(\frac{\theta}{2}\right)\pauliI - i \sin\!\left(\frac{\theta}{2}\right)(\hat{n}\cdot\vecpauli).
$$

---

## 5. Sistemas Abiertos y Geometría Variacional (`S08`–`S18`)

- **Bola de Bloch $\BlochBall$:** $\rho(\vec{r}) = \frac{1}{2}(\pauliI + \vec{r}\cdot\vecpauli)$ con $r_k = \Tr(\rho\,\sigma_k)$ y pureza $\Tr(\rho^2) = \frac{1}{2}(1 + \lVert\vec{r}\rVert^2)$.
- **Canales CPTP (Kraus):** $\mathcal{E}(\rho) = \sum_k E_k \rho E_k^\dagger$ con $\sum_k E_k^\dagger E_k = \pauliI$.
- **Fidelidad de Uhlmann-Jozsa (convención cuadrática, coincidente con Qiskit):** $\Fidelity(\rho, \sigma) = \big(\Tr\sqrt{\sqrt{\rho}\,\sigma\,\sqrt{\rho}}\big)^2 \in [0, 1]$.
- **Distancia traza:** $\TraceDist(\rho, \sigma) = \frac{1}{2}\lVert\rho - \sigma\rVert_1 \in [0, 1]$.
- **Métrica de Fubini-Study:** $g_{ij}(\vec{\theta}) = \operatorname{Re}\big[\braket{\partial_i \psi}{\partial_j \psi} - \braket{\partial_i \psi}{\psi}\braket{\psi}{\partial_j \psi}\big]$.

---

## 6. Macros Canónicas (`Common/qc_macros.sty`)

| Macro | Render | Uso |
| :--- | :--- | :--- |
| `\ket{0}`, `\bra{\phi}`, `\braket{\phi}{\psi}` | $\lvert 0\rangle$, $\langle\phi\rvert$, $\langle\phi\mid\psi\rangle$ | Notación de Dirac consistente |
| `\ketbra{\psi}{\psi}`, `\mel{\phi}{A}{\psi}` | $\lvert\psi\rangle\langle\psi\rvert$, $\langle\phi\rvert A\lvert\psi\rangle$ | Proyectores y elementos matriciales |
| `\Simplex`, `\Hilb`, `\DensityOp`, `\BlochBall` | $\Delta$, $\mathcal{H}$, $\mathcal{D}$, $\mathbb{B}^3$ | Espacios físicos y estadísticos |
| `\U`, `\SU`, `\SO`, `\Orth` | $\mathrm{U}$, $\mathrm{SU}$, $\mathrm{SO}$, $\mathrm{O}$ | Grupos de simetría y evolución |
| `\term{...}`, `\eqbox{...}` | Resaltado / caja turquesa | Conceptos y teoremas clave |

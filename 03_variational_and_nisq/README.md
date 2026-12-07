# Módulo 03 · Algoritmos Variacionales y Realidad NISQ

- **Alcance físico-matemático:** Mapeos fermiónicos (Jordan-Wigner, Bravyi-Kitaev), VQE para espines y moléculas pequeñas, QAOA sobre hamiltonianos de Ising/QUBO, agrupamiento *qubit-wise commuting* (QWC) de cadenas de Pauli y mitigación de errores (ZNE, TREX, mitigación de lectura).
- **Stack técnico:** `qclab` + **Qiskit 1.x/2.x** (`SparsePauliOp`, `EstimatorV2`, `generate_preset_pass_manager`, ruido Heavy-Hex).
- **Criterio de dominio:** Construir un estimador propio por agrupamiento de Pauli antes de usar `EstimatorV2` y reducir sistemáticamente el sesgo energético bajo ruido realista.

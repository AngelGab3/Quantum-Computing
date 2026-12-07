# Archivo Legacy (Notebooks Iniciales)

Este directorio conserva intactos los notebooks exploratorios iniciales del repositorio antes de la reestructuración modular bajo la **Tríada de Rigor** (`Notas LaTeX -> src/qclab/ (Quantum TDD) -> SDK moderno + NISQ`).

## Contenido preservado

- [`qiskit/`](qiskit/): Primeros experimentos con estados de Bell, modelado de ruido tipo `ibmq_lima`, tomografía de estados y teleportación cuántica.
- [`cirq/`](cirq/): Prototipos iniciales de superposición (`H`), pares EPR, convergencia estadística de la regla de Born, generador cuántico de números aleatorios (QRNG) con *rejection sampling* y teleportación paramétrica.

## Plan de migración

Los temas de estas libretas se reescriben y profundizan progresivamente en [`../01_foundations_and_open_systems/`](../01_foundations_and_open_systems/) utilizando Qiskit 1.x/2.x (`SamplerV2`, `EstimatorV2`, `PassManager`), circuitos dinámicos (`if_test`) y el paquete propio `qclab`.

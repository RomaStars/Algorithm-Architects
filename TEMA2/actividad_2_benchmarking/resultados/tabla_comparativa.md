# Resultados Comparativos del Benchmarking (Actividad II)

## Resumen del experimento

- **Algoritmo evaluado:** Conteo y clasificación de números primos por división de prueba en el rango $[2, N]$ con detección de primos gemelos y cálculo de checksum modular ($\text{MOD} = 1\,000\,000\,007$).
- **Tamaño de entrada ($N$):** `800000` (recibido por línea de comandos en tiempo de ejecución).
- **Entorno unificado:** Ubuntu 24.04.5 LTS (Linux 6.6.159+ x86_64, Google Colab), Intel Xeon @ 2.20 GHz (1 núcleo / 2 hilos), 12 GiB RAM. Ver detalles completos en [hardware_specs.txt](./hardware_specs.txt).
- **Metodología:** 1 ejecución previa de calentamiento (*warm-up*) descartada + 5 ejecuciones medidas por lenguaje. El consumo pico de memoria corresponde al máximo *Maximum Resident Set Size* (Max RSS) reportado por `/usr/bin/time -v`.
- **Verificación de equivalencia funcional:** Las 4 implementaciones produjeron exactamente la misma salida:
  - `limite: 800000`
  - `primos_encontrados: 63951`
  - `pares_gemelos: 6766`
  - `checksum: 907243477`

---

## Tabla Comparativa Principal

| Lenguaje de Programación | Paradigma Dominante | Mecanismo de Ejecución y Compilación | Tiempo de Ejecución Promedio (ms) | Consumo de Memoria Pico (MB) |
| :--- | :--- | :--- | :---: | :---: |
| **R** (4.6.2) | Multiparadigma (Funcional, Imperativo, Vectorial/Estadístico) | Interpretado con compilación a bytecode interna | 8972.47 | 75.39 |
| **Python** (3.13.18) | Multiparadigma (Imperativo, Orientado a Objetos, Funcional) | Compilado a bytecode e interpretado en VM (CPython) | 3601.23 | 10.62 |
| **Rust** (1.100.1) | Multiparadigma (Imperativo, Sistemas, Funcional, Concurrente) | Compilado AOT a código máquina nativo (LLVM `--release`, LTO) | 84.70 | 1.88 |
| **Mojo** (1.2.0) | Multiparadigma (Sistemas, Imperativo, Orientado a Objetos, Metaprogramación) | Compilado AOT a código máquina nativo (MLIR + LLVM) | 110.31 | 8.88 |

---

## Estadísticas Detalladas de las 5 Corridas

| Lenguaje | Promedio (ms) | Desv. Estándar (ms) | Mínimo (ms) | Máximo (ms) | Memoria RSS Pico (MB) | Memoria RSS Promedio (MB) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **R** | 8972.47 | 1131.46 | 7585.50 | 10059.95 | 75.39 | 75.13 |
| **Python** | 3601.23 | 771.34 | 3216.45 | 4979.51 | 10.62 | 10.57 |
| **Mojo** | 110.31 | 7.15 | 106.05 | 122.99 | 8.88 | 8.88 |
| **Rust** | 84.70 | 0.88 | 83.80 | 85.84 | 1.88 | 1.75 |

---

## Tabla de Aceleración (*Speedup*)

Tomando como referencia base el lenguaje más lento de la prueba (**R**, `8972.47 ms` y `75.39 MB` de memoria pico):

| Lenguaje | Tiempo Promedio (ms) | Aceleración (*Speedup* vs. R) | Aceleración (*Speedup* vs. Python) | Reducción de Memoria Pico (vs. R) |
| :--- | :---: | :---: | :---: | :---: |
| **R** | 8972.47 | 1.00x (base) | 0.40x | 1.00x (base) |
| **Python** | 3601.23 | 2.49x | 1.00x | 7.10x menor |
| **Mojo** | 110.31 | 81.34x | 32.65x | 8.49x menor |
| **Rust** | 84.70 | 105.93x | 42.52x | 40.10x menor |

---

## [PENDIENTE INTEGRANTE 3: Discusión Técnica]

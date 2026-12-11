# 🚀 Tema II: Paradigmas de Programación, Análisis Morfosintáctico, Benchmarking y Diseño de DSL (`DRONEX`)

[![UNEG](https://img.shields.io/badge/Universidad-UNEG-1B365D?style=for-the-badge)](https://www.uneg.edu.ve/)
[![Carrera](https://img.shields.io/badge/Carrera-Ingenier%C3%ADa%20en%20Inform%C3%A1tica-2B6CB0?style=for-the-badge)]()
[![Asignatura](https://img.shields.io/badge/Asignatura-Lenguajes%20y%20Compiladores-2C7A7B?style=for-the-badge)]()
[![Equipo](https://img.shields.io/badge/Equipo-Algorithm%20Architects-4A5568?style=for-the-badge)]()

Repositorio oficial del proyecto de investigación y desarrollo práctico correspondiente al **Tema II (Los Lenguajes de Programación)** de la asignatura **Lenguajes y Compiladores** (Secciones 1 y 3, Período 2026-II) de la **Universidad Nacional Experimental de Guayana (UNEG)**.

---

## 📋 Tabla de Contenidos
1. [Descripción General del Proyecto](#-descripción-general-del-proyecto)
2. [Equipo de Desarrollo (Algorithm Architects)](#-equipo-de-desarrollo-algorithm-architects)
3. [Estructura del Repositorio](#-estructura-del-repositorio)
4. [Actividad I: Matriz Descriptiva y Convergencia Multiparadigma](#-actividad-i-matriz-descriptiva-y-convergencia-multiparadigma)
5. [Actividad II: Análisis Morfosintáctico y Benchmarking Empírico](#-actividad-ii-análisis-morfosintáctico-y-benchmarking-empírico)
6. [Actividad III: Diseño del DSL `DRONEX` (Control Autónomo de Drones)](#-actividad-iii-diseño-del-dsl-dronex-control-autónomo-de-drones)
7. [Guía de Instalación, Compilación y Reproducción](#-guía-de-instalación-compilación-y-reproducción)
8. [Referencias Bibliográficas](#-referencias-bibliográficas)

---

## 📖 Descripción General del Proyecto

Desde la óptica de la ingeniería de compiladores, un lenguaje de programación no es simplemente una herramienta sintáctica estática, sino un producto de software cuya arquitectura léxica, morfológica y sintáctica condiciona directamente su expresividad, seguridad operacional y desempeño computacional.

Este repositorio consolida los artefactos teóricos, experimentales y de diseño lingüístico desarrollados en tres grandes ejes:
* **Estudio Paradigmático:** Comparativa crítica de los paradigmas imperativo, orientado a objetos, funcional, lógico/declarativo y concurrente basado en actores, junto con el fenómeno de convergencia multiparadigma.
* **Análisis Morfosintáctico y Benchmarking:** Evaluación formal (niveles léxico y sintáctico) y medición empírica de rendimiento y memoria pico sobre una carga intensiva de CPU ($N = 800.000$) comparando entornos interpretados (**R 4.6.2**, **Python 3.13.18**) frente a compilación anticipada nativa sobre LLVM/MLIR (**Rust 1.100.1**, **Mojo 1.2.0**).
* **Ingeniería de Lenguajes de Dominio Específico (DSL):** Especificación léxica, gramática libre de contexto (BNF) y programas operativos para **DRONEX**, un DSL orientado a sistemas ciberfísicos de vuelo autónomo de drones.

---

## 👥 Equipo de Desarrollo (`Algorithm Architects`)

* **Docente:** MSc. Ing. Félix Márquez (`fmarquez@e.uneg.edu.ve`)
* **Institución:** Universidad Nacional Experimental de Guayana (UNEG) — Vicerrectorado Académico, Coordinación de Ingeniería en Informática.

| Integrante | Rol en el Proyecto | Responsabilidad Principal |
| :--- | :--- | :--- |
| **Alexander Fernández** | Coordinador Teórico & Documentación APA | Matriz de paradigmas (Actividad I), consolidación del informe final PDF y normalización APA. |
| **Joan Rodríguez** | Ingeniero de Benchmarking & Sistemas | Implementación en R, Python, Rust y Mojo; entorno controlado Linux y pruebas de rendimiento. |
| **Machalaxk Franco** | Analista Morfosintáctico | Estudio léxico (tokens, indentación, tipado), gramáticas EBNF/AST y discusión técnica. |
| **Erick Sumoza** | Arquitecto del Lenguaje DSL (`DRONEX`) | Especificación léxica/BNF de `DRONEX`, validador léxico y programas de escenarios operativos A y B. |

---

## 📂 Estructura del Repositorio

```text
TEMA2/
├── Actividad 2 Benchmarking/
│   ├── mojo/
│   │   ├── benchmark.mojo                 # Implementación nativa en Mojo 1.2.0 (MLIR + LLVM)
│   │   └── README.md                      # Instrucciones de compilación y ejecución en Mojo
│   ├── python/
│   │   ├── benchmark.py                   # Implementación en Python 3.13.18 (CPython)
│   │   └── README.md                      # Instrucciones de ejecución en Python
│   ├── r/
│   │   ├── benchmark.R                    # Implementación en GNU R 4.6.2 (literales enteros L)
│   │   └── README.md                      # Instrucciones de ejecución con Rscript
│   ├── rust/
│   │   ├── src/
│   │   │   └── main.rs                    # Implementación en Rust 1.100.1 (LLVM release + LTO)
│   │   ├── Cargo.toml                     # Configuración de paquete y perfil de optimización O3
│   │   └── README.md                      # Instrucciones de compilación con Cargo
│   └── resultados/
│       ├── hardware_specs.txt             # Especificaciones del entorno unificado Ubuntu/Colab
│       └── tabla_comparativa.md           # Métricas empíricas, desviación estándar y análisis
│
├── Actividad 3 DSL/
│   ├── Especificaciones/
│   │   ├── reglas_lexicas_tokens.md       # Alfabeto, reglas de desambiguación y tabla de tokens
│   │   └── gramatica_sintaxis.md          # Gramática formal BNF/EBNF y precedencia de operadores
│   ├── Programas/
│   │   ├── escenario_a_evasion.dsl        # Misión de patrulla con evasión y batería crítica (RTL)
│   │   └── escenario_b_entrega.dsl        # Misión de entrega con pre-chequeo y plan alternativo
│   ├── README.md                          # Documentación técnica del DSL DRONEX
│
├── Informe Tema II Algorithm Architects.pdf # Documento final de investigación (Normas APA)
├── Enlace_de_Defensa.txt                  # Enlaces a las defensas técnicas individuales (Fase II)
├── .gitignore                             # Exclusión de binarios compilados y temporales
└── README.md                              # Documentación principal del repositorio (este archivo)
```

---

## 🧠 Actividad I: Matriz Descriptiva y Convergencia Multiparadigma

Se analizaron cinco paradigmas fundamentales bajo seis ejes arquitectónicos (modelo computacional, gestión de estado/memoria, flujo de control, mecanismos de abstracción, implicaciones en el compilador/*runtime* y riesgos):
1. **Imperativo / Estructural:** Abstracción directa de Von Neumann, mutabilidad *in-place*, Grafos de Flujo de Control (CFG) y optimización SSA frente a problemas de *aliasing*.
2. **Orientado a Objetos (POO):** Encapsulamiento, enlace dinámico mediante *vtables* (C++) o resolución en VM (Java/Python), y composición frente a herencia.
3. **Funcional:** Cálculo $\lambda$, inmutabilidad, estructuras persistentes, transparencia referencial y evaluación perezosa (*thunks*).
4. **Lógico / Declarativo:** Resolución SLD sobre cláusulas de Horn, unificación bidireccional y ejecución sobre la Máquina Abstracta de Warren (WAM).
5. **Concurrente / Basado en Actores:** Modelo *shared-nothing* con paso de mensajes asíncronos y mitigación estática de *data races* (como el modelo de *ownership* en Rust).

---

## ⚡ Actividad II: Análisis Morfosintáctico y Benchmarking Empírico

### Algoritmo Evaluado
Conteo y clasificación determinista de números primos por división de prueba en el rango $[2, N]$ con $N = 800.000$, acoplado a la detección de pares de primos gemelos y cálculo de checksum modular ($\bmod\ 1.000.000.007$) usando exclusivamente aritmética escalar entera y control de flujo nativo.

* **Salida determinista verificada en los 4 entornos:**
  * Primos encontrados: `63.951`
  * Pares gemelos: `6.766`
  * Checksum modular: `907243477`

### Entorno Controlado de Pruebas
* **Sistema Operativo:** Ubuntu 24.04.5 LTS (`Linux 6.6.159+ x86_64`, instancia unificada Google Colab)
* **CPU:** Intel(R) Xeon(R) CPU @ 2.20 GHz (1 núcleo físico / 2 vCPUs)
* **Memoria RAM:** 12 GiB total
* **Protocolo:** 1 corrida de calentamiento (*warm-up*) descartada + 5 corridas válidas medidas con `time.perf_counter_ns()` y `/usr/bin/time -v` (Max RSS).

### Resultados Empíricos ($N = 800.000$)

| Lenguaje | Versión | Paradigma Dominante | Mecanismo de Traducción / Ejecución | Tiempo Promedio (ms) | Desv. Estándar $\sigma$ (ms) | Memoria Pico RSS (MB) | Aceleración vs. R |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: |
| **Rust** | `1.100.1` | Sistemas / Multiparadigma | Compilado AOT nativo (`LLVM`, `-O3`, `LTO`) | **84,70** | 0,88 | **1,88** | **105,93×** |
| **Mojo** | `1.2.0` | Sistemas / IA / Multiparadigma | Compilado AOT nativo (`MLIR + LLVM`) | **110,31** | 7,15 | **8,88** | **81,34×** |
| **Python** | `3.13.18` | Multiparadigma (OO, Imperativo, Func.) | Bytecode e interpretación en VM (`CPython` + GIL) | **3.601,23** | 771,34 | **10,62** | **2,49×** |
| **R** | `4.6.2` | Funcional / Imperativo / Vectorial | Interpretado con bytecode interno (`GNU R`) | **8.972,47** | 1.131,46 | **75,39** | **1,00×** |

> **Hallazgo clave:** Python y Mojo comparten la misma arquitectura léxico-sintáctica basada en indentación significativa (`INDENT`/`DEDENT`), pero Mojo logra una aceleración de **32,65×** sobre CPython al reemplazar el tipado dinámico de objetos `PyObject` en el *heap* y el GIL por tipos de valor estáticos (`Int`) y evaluación en compilación (`comptime`).

---

## 🚁 Actividad III: Diseño del DSL `DRONEX` (Control Autónomo de Drones)

**DRONEX** es un Lenguaje de Dominio Específico (DSL) imperativo-reactivo diseñado para la supervisión autónoma e Interfaz Hombre-Máquina (HMI) de vehículos aéreos no tripulados (UAV), abstrayendo cinco subsistemas del *flight controller*: propulsión BLDC, navegación IMU/GNSS/LiDAR, telemetría de batería LiPo, sensores de proximidad y carga útil.

### Características Formales
* **Análisis Léxico:** Alfabeto ASCII, descarte de comentarios (`//` y `/* ... */`), desambiguación por *maximal munch* y prioridad de palabras reservadas/primitivas sobre identificadores (`[a-zA-Z_][a-zA-Z0-9_]*`).
* **Gramática Libre de Contexto (BNF):** Bloques estructurados mediante `mision <ID> { ... }`, condicionales sin ambigüedad (`si ... entonces ... sino_si ... sino ... fin_si`) y bucles controlados (`mientras ... hacer ... fin_mientras`).
* **Primitivas Físicas:** `armar_motores()`, `desarmar_motores()`, `despegar()`, `aterrizar_seguro()`, `mover_a(x, y, z)`, `ascender_relativo()`, `leer_altitud()`, `leer_bateria()`, `distancia_obstaculo()`, `lectura_estable()`, `activar_retorno_base()`, `liberar_carga()`, `activar_baliza()`, `registrar_evento()`.

### Programas Operativos Validados
1. **`escenario_a_evasion.dsl`:** Patrulla autónoma continua con prioridad energética (si `bateria < 18.0%`, aborta y activa Retorno a Base `RTL`) y evasión vertical/vectorial ante obstáculos cercanos (`< 3.5 m`).
2. **`escenario_b_entrega.dsl`:** Misión de entrega con doble validación de seguridad (pre-chequeo en tierra y reevaluación en ruta antes de `liberar_carga()`), ejecutando plan alternativo y desarmado seguro de motores ante condiciones adversas.

---

## 🛠️ Guía de Instalación, Compilación y Reproducción

Clona el repositorio y accede al directorio del proyecto:
```bash
git clone https://github.com/RomaStars/Algorithm-Architects.git
cd Algorithm-Architects/TEMA2
```

### 1. Reproducir los Benchmarks (Actividad II)

#### 🦀 Rust (Compilación AOT optimizada)
```bash
cd "Actividad 2 Benchmarking/rust"
cargo build --release
./target/release/benchmark_primos 800000
```

#### 🔥 Mojo (Compilación AOT vía MLIR/LLVM)
```bash
cd "Actividad 2 Benchmarking/mojo"
mojo build benchmark.mojo -o benchmark_mojo
./benchmark_mojo 800000
```

#### 🐍 Python 3
```bash
cd "Actividad 2 Benchmarking/python"
python3 benchmark.py 800000
```

#### 📊 GNU R
```bash
cd "Actividad 2 Benchmarking/r"
Rscript benchmark.R 800000
```

### 2. Ejecutar el Validador Léxico de `DRONEX` (Actividad III)
Para comprobar la tokenización determinista de ambos escenarios operativos:
```bash
cd "Actividad 3 DSL"
python validar_lexico.py
```

---

## 📚 Referencias Bibliográficas

* Aho, A. V., Lam, M. S., Sethi, R., & Ullman, J. D. (2006). *Compilers: Principles, techniques, and tools* (2nd ed.). Addison-Wesley.
* Alfonseca Moreno, M., de la Cruz Echeandía, M., Ortega de la Puente, A., & Pulido Cañabate, E. (2006). *Compiladores e intérpretes: teoría y práctica*. Pearson Educación.
* Hewitt, C., Bishop, P., & Steiger, R. (1973). A universal modular ACTOR formalism for artificial intelligence. *Proceedings of IJCAI'73*, 235–245.
* Hughes, J. (1989). Why functional programming matters. *The Computer Journal*, *32*(2), 98–107.
* Kowalski, R. A. (1974). Predicate logic as programming language. *Information Processing 74 (IFIP)*, 569–574.
* Modular Inc. (2025). *Mojo documentation*. https://docs.modular.com/
* Python Software Foundation. (2025). *The Python Language Reference*. https://docs.python.org/3/reference/
* R Core Team. (2025). *The R Language Definition*. https://cran.r-project.org/doc/manuals/r-release/R-lang.html
* Rust Project Developers. (2025). *The Rust Reference*. https://doc.rust-lang.org/reference/
* Scott, M. L. (2016). *Programming language pragmatics* (4th ed.). Morgan Kaufmann.
* Sebesta, R. W. (2019). *Concepts of programming languages* (12th ed.). Pearson.

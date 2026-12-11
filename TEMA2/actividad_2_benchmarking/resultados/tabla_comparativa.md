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

## Discusión Técnica

## 1. El Front-End, el Análisis Sintáctico y la Construcción del AST

Los resultados empíricos obtenidos en el experimento de benchmarking confirman de manera contundente la teoría clásica del **front-end** en la ingeniería de compiladores (Aho et al., 2006; Alfonseca Moreno et al., 2006). En el procesamiento de lenguajes de programación, las etapas léxica y sintáctica no se limitan a verificar la validez gramatical del código fuente; su propósito fundamental es transformar la secuencia plana de caracteres en un **Árbol de Sintaxis Abstracta (AST)** (*Abstract Syntax Tree*). El **AST** actúa como la representación intermedia primaria sobre la cual se proyecta la semántica del lenguaje. Cuando una gramática permite tipado dinámico y evaluación diferida, los nodos del **AST** deben conservar metadatos genéricos y descriptores de tipos en tiempo de ejecución. Esto imposibilita que las fases posteriores de síntesis determinen la disposición física de la memoria de manera previa (Scott, 2016). Por el contrario, cuando la estructura gramatical exige o deduce tipos estáticos con semántica de valores explícita, el **AST** se decanta en una representación intermedia altamente estructurada y sin ambigüedades. Esta representación habilita al **back-end** del compilador para aplicar optimizaciones algebraicas, reordenamiento de instrucciones y asignación directa en registros del procesador. En la prueba evaluada (conteo de números primos y primos gemelos hasta **N = 800,000**), la brecha de rendimiento entre lenguajes compilados (**Rust** y **Mojo**) e interpretados (**Python** y **R**) refleja exactamente la densidad semántica transmitida desde el **front-end** hacia el motor de ejecución.

## 2. Rust: Optimización de Hardware, Ownership y Configuración de Cargo

El desempeño sobresaliente de **Rust**, con un tiempo medio de ejecución de **84.70 ms** y un consumo de memoria pico de apenas **1.88 MB**, ejemplifica el máximo exponente de las **abstracciones de costo cero** (*zero-cost abstractions*). Al analizar el archivo de configuración del proyecto (`Cargo.toml`), se observa la especificación explícita del perfil de liberación (`[profile.release]`), donde se configuran parámetros críticos de compilación: `opt-level = 3`, `lto = true` (*Link-Time Optimization*) y `codegen-units = 1`. Desde la perspectiva de la compilación anticipada (**AOT** - *Ahead-Of-Time*) mediante la infraestructura de **LLVM**, esta combinación instruye al compilador a fusionar todas las unidades de codificación en un único módulo global. Esto permite aplicar **LTO** agresivo en todo el ejecutable, facilitando el inlining profundo de funciones, la eliminación de código muerto (*Dead Code Elimination*) y la propagación de constantes a nivel de ensamblador.

Asimismo, la revisión del código fuente (`main.rs`) evidencia cómo el tipo de dato primitivo `i64` se vincula estáticamente a los literales y variables, permitiendo que la construcción del bucle con rango inclusivo `2..=limite` se traduzca en saltos condicionales eficientes y registros de máquina de 64 bits sin asignaciones temporales en el montón (*heap*). El factor determinante en la eficiencia de memoria de **Rust** radica en su modelo formal de propiedad (*Ownership*), transferencias (*moves*) y préstamos (*borrowing*), formalizado en la semántica **Oxide** (Weiss et al., 2019) y verificado por la herramienta **KRust** (Wang et al., 2018). Al verificar estáticamente la vida media (*lifetime*) de cada variable mediante el **borrow checker** durante la fase de análisis semántico, **Rust** garantiza la gestión determinista del espacio en la pila (*stack*) y elimina por completo la necesidad de un **Garbage Collector** o recolector de basura. Esto previene pausas de latencia e hiperpaginación de memoria.

## 3. Mojo: MLIR, Bajada Progresiva y Rendimiento Nativo

En una posición tecnológica sumamente competitiva se sitúa **Mojo**, alcanzando un tiempo promedio de **110.31 ms** y una huella de memoria de **8.88 MB**. **Mojo** ha sido diseñado como un lenguaje de sistemas que adopta la sintaxis legible de **Python**, pero reemplaza su motor de ejecución mediante la infraestructura **MLIR** (*Multi-Level Intermediate Representation*) combinada con el generador de código de **LLVM** (Bogaert & Paolillo, 2025; Godoy et al., 2025). La clave arquitectónica de **Mojo** radica en el concepto de **bajada progresiva** (*progressive lowering*): la representación sintáctica de alto nivel se traduce paulatinamente a través de múltiples dialectos de representación intermedia hasta alcanzar el código objeto nativo.

Al declarar tipos de datos explícitos como `Int` (equivalente a enteros de 64 bits) y utilizar firmas de función rígidas (`fn`), el **front-end** de **Mojo** transmite la amplitud exacta en bits y la semántica de valores hacia el optimizador de **MLIR**. Esto permite aplicar transformaciones de desenrollado de bucles (*loop unrolling*), optimizaciones de localidad en la memoria caché y **autovectorización SIMD** (*Single Instruction, Multiple Data*). Como resultado, **Mojo** elimina la sobrecarga de interpretación y la gestión dinámica de punteros, logrando un desempeño nativo cercano al de C y **Rust** sin abandonar la expresividad sintáctica (Bogaert & Paolillo, 2025).

## 4. Python y CPython: La Sobrecarga de PyObject, la Interpretación y el GIL

En contraposición, **Python** (evaluado en CPython 3.13.18) registró un tiempo promedio de **3601.23 ms** y un consumo de memoria pico de **10.62 MB**. Esta degradación de rendimiento es una consecuencia directa de la arquitectura del intérprete y el diseño de su **front-end**. En **Python**, la naturaleza dinámicamente tipada exige que todo valor escalar se envuelva dentro de la estructura de datos `PyObject` en la memoria *heap*. Un simple número entero no es un valor crudo en un registro del procesador, sino una entidad compleja que almacena un contador de referencias, metadatos de tipo y el valor numérico.

Durante la ejecución del bucle `while` en el código de prueba (`benchmark.py`), el bucle evaluador de bytecode (`ceval.c`) debe realizar una inspección de tipos en tiempo de ejecución (*dynamic type dispatch*) por cada operación aritmética y lógica, además de actualizar dinámicamente el conteo de referencias para la gestión de memoria por **Garbage Collection** (Scott, 2016). Adicionalmente, la presencia del **Global Interpreter Lock (GIL)** en CPython impone un bloqueo global que serializa el acceso al estado del intérprete. Esto impide cualquier tipo de paralelismo nativo de hilos en la CPU y añade sobrecarga en la sincronización de instrucciones (Alfonseca Moreno et al., 2006).

## 5. R: Semántica Vectorial, Asignación en Heap y Copy-on-Modify

El caso de **R** resulta ser el más crítico del estudio, con un tiempo promedio de **8972.47 ms** y una huella de memoria masiva de **75.39 MB**. El análisis técnico de la implementación (`benchmark.R`) explica las causas de esta marcada ineficiencia. **R** es un lenguaje diseñado bajo un paradigma funcional y primariamente vectorial, donde los tipos escalares no existen de forma aislada, sino como vectores de longitud uno. A pesar de que en el código fuente se intentó optimizar el programa utilizando el sufijo de entero `L` (por ejemplo, `2L:limite` y `3L`), la instrucción sintáctica `for (numero in 2L:limite)` obliga al motor de **R** a invocar la función de secuencia `:`. Esto fuerza la asignación e instanciación en el *heap* de un vector continuo con los 800,000 elementos enteros de 64 bits antes de comenzar la primera iteración del bucle.

Esta reserva masiva en el montón de memoria explica por qué **R** consumió **75.39 MB** de memoria RAM (una cifra **40.10 veces mayor** que la de **Rust**). Sumado a esto, el motor de **R** aplica la regla semántica de **copia al modificar** (*copy-on-modify*): cada modificación o evaluación escalar dentro de un bucle iterativo tradicional genera duplicaciones invisibles en memoria y consultas constantes a la tabla de símbolos del entorno, penalizando severamente el rendimiento en algoritmos numéricos no vectorizados (Alfonseca Moreno et al., 2006; Scott, 2016).

## 6. Síntesis del Speedup y Conclusiones del Diseño Morfosintáctico

Los datos cuantitativos de la aceleración relativa (**Speedup**) resumen con claridad el impacto de estas decisiones de diseño: tomando como referencia a **R** (el lenguaje más lento de la prueba), **Rust** alcanzó una aceleración de **105.93x** (siendo **42.52x** más rápido que **Python**), mientras que **Mojo** logró un **Speedup** de **81.34x** respecto a **R** (y **32.65x** frente a **Python**). En cuanto a la eficiencia de almacenamiento, **Rust** redujo la huella de memoria pico en un factor de **40.10x** respecto a **R**, mientras que **Mojo** la redujo en **8.49x** y **Python** en **7.10x**.

En conclusión, la comparación crítica entre **R**, **Python**, **Rust** y **Mojo** demuestra que la especificación de las reglas léxicas y sintácticas en el **front-end** no constituye una mera decisión cosmética sobre la legibilidad del código. Por el contrario, representa el marco estructural que determina qué optimizaciones puede aplicar el **back-end** (Aho et al., 2006). Mientras que la sintaxis permisiva con tipado dinámico facilita el prototipado a costa de imponer barreras insuperables de chequeo dinámico y sobrecarga de memoria, la sintaxis estrictamente tipada y con semántica de propiedad permite traducir el código fuente en representaciones intermedias limpias (**LLVM IR** / **MLIR**). Estas representaciones son aprovechadas por las arquitecturas modernas para alcanzar el rendimiento nativo de costo cero.

## 7. Referencias Bibliográficas

Aho, A. V., Lam, M. S., Sethi, R., & Ullman, J. D. (2006). *Compilers: Principles, techniques, and tools* (2nd ed.). Addison-Wesley.

Alfonseca Moreno, M., de la Cruz Echeandía, M., Ortega de la Puente, A., & Pulido Cañabate, E. (2006). *Compiladores e intérpretes: teoría y práctica*. Pearson Educación.

Bogaert, A., & Paolillo, A. (2025). *Is Mojo ready for real-time? A language evaluation for time-sensitive system software* [Conferencia]. Workshop on Operating Systems Platforms for Embedded Real-Time Applications (OSPERT 2025). https://antonio.paolillo.be/publications/conferences/rtns25_mojo_paper.pdf

Godoy, W. F., Melnichenko, T., Valero-Lara, P., Elwasif, W., Fackler, P., Da Silva, R. F., Teranishi, K., & Vetter, J. S. (2025). *Mojo: MLIR-based performance-portable HPC science kernels on GPUs for the Python ecosystem* [Preprint]. arXiv. https://arxiv.org/abs/2509.21039

Scott, M. L. (2016). *Programming language pragmatics* (4th ed.). Morgan Kaufmann.

Wang, F., Song, F., Zhang, M., Zhu, X., & Zhang, J. (2018). *KRust: A formal executable semantics of Rust* [Preprint]. arXiv. https://arxiv.org/abs/1804.10806

Weiss, A., Gierczak, D., Patterson, A., & Ahmed, A. (2019). *Oxide: The essence of Rust* [Preprint]. arXiv. https://arxiv.org/abs/1903.00982

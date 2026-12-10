# Tema 2: Los Lenguajes de Programación — Paradigmas, Propósito, Estructuras Morfosintácticas y DSL

**Asignatura:** Lenguajes y Compiladores (2026-II — Sección 01)  
**Institución:** Universidad Nacional Experimental de Guayana (UNEG) — Vicerrectorado Académico  
**Carrera:** Ingeniería en Informática  
**Profesor:** Msc. Félix Márquez (`fmarquez@e.uneg.edu.ve`)  
**Grupo:** Algorithm Architects  

---

## 📋 Descripción del Proyecto

Este directorio contiene los entregables de la **Asignación II (Tema 2: Los lenguajes de programación)**, orientada a analizar los lenguajes de programación como artefactos formales de ingeniería de software cuyas decisiones morfológicas, léxicas, sintácticas y paradigmáticas determinan directamente el desempeño y la confiabilidad de los sistemas.

El proyecto se organiza en tres actividades fundamentales:

1. **Actividad I — Matriz Descriptiva y Análisis Paradigmático (Integrante 1):** Estudio crítico de los paradigmas clásicos y emergentes (*Imperativo/Estructural*, *Orientado a Objetos*, *Funcional*, *Lógico/Declarativo* y *Concurrente/Basado en Actores*), sus implicaciones sobre el compilador/runtime y el fenómeno contemporáneo de la convergencia multiparadigma.
2. **Actividad II — Estudio Morfosintáctico y Benchmarking en Procesamiento Intensivo (Integrantes 2 y 3):** Comparación léxica, sintáctica y empírica (tiempo de ejecución en `ms` y consumo pico de memoria en `MB`) de un mismo algoritmo de cómputo intensivo implementado en **R**, **Python**, **Rust** y **Mojo**.
3. **Actividad III — Diseño de un DSL para Sistemas Ciberfísicos de Vuelo y Control de Drones (Integrante 4):** Especificación formal del alfabeto, reglas léxicas, palabras clave operacionales, gramática y dos programas completos de misión (Evasión Dinámica/Batería Crítica y Misión de Entrega en Entorno Variable).

---

## 📁 Estructura del Repositorio (`TEMA2`)

```text
TEMA2/
├── README.md                          # Documentación conceptual y guía de reproducción (Integrantes 1 y 2)
├── docs/
│   ├── informe_investigacion.pdf      # Informe final consolidado en formato APA (Integrante 1)
│   ├── 01_marco_teorico_paradigmas.md # Resumen, Introducción, Actividad I, Conclusiones y APA (Integrante 1)
│   ├── 02_estudio_morfosintactico.md  # Análisis léxico, sintáctico y discusión técnica (Integrante 3)
│   └── 03_especificacion_dsl.md       # Especificación formal del DSL de drones (Integrante 4)
├── actividad_2_benchmarking/
│   ├── r/
│   │   ├── benchmark.R
│   │   └── README.md
│   ├── python/
│   │   ├── benchmark.py
│   │   └── README.md
│   ├── rust/
│   │   ├── Cargo.toml
│   │   ├── src/main.rs
│   │   └── README.md
│   ├── mojo/
│   │   ├── benchmark.mojo
│   │   └── README.md
│   └── resultados/
│       ├── hardware_specs.txt
│       └── tabla_comparativa.md
└── Actividad 3 DSL/
    ├── README.md
    └── Programas/
        ├── escenario_a_evasion.dsl
        └── escenario_b_entrega.dsl
```

---

## 🧠 Fundamento Conceptual (Actividad I — Integrante 1)

El documento [01_marco_teorico_paradigmas.md](docs/01_marco_teorico_paradigmas.md) desarrolla la base teórica de la investigación:

* **Niveles de análisis formal:** Delimitación entre el nivel *morfológico* (reglas de lexemas y AFD sobre lenguajes regulares tipo 3), *léxico* (tokenización determinista frente a tokenización estadística de LLMs), *sintáctico* (gramáticas independientes del contexto tipo 2 y autómata a pila/AST) y *semántico* (tabla de símbolos y gramáticas de atributos), apoyado en Alfonseca Moreno et al. (2006).
* **Taxonomía y matriz de paradigmas:**
  * **Imperativo / Estructural:** Estado explícito mutable en memoria, secuenciación determinista y efectos secundarios frente al análisis de flujo de datos y alias en el compilador.
  * **Orientado a Objetos (POO):** Encapsulamiento de estado y comportamiento, polimorfismo (*vtables* vs. genéricos) y contraste arquitectónico entre **herencia** y **composición**.
  * **Funcional:** Inmutabilidad, funciones como ciudadanos de primer orden, transparencia referencial, evaluación perezosa (*lazy evaluation*) y aislamiento de efectos colaterales.
  * **Lógico / Declarativo:** Relaciones simbólicas, unificación bidireccional, resolución SLD de cláusulas de Horn y abstracción total del flujo de control ($Algoritmo = L\acute{o}gica + Control$).
  * **Concurrente / Basado en Actores:** Paso de mensajes asíncronos, aislamiento estricto de estado (*shared-nothing*) y prevención de condiciones de carrera desde el diseño del lenguaje.
* **Convergencia multiparadigma:** Análisis de cómo **R**, **Python**, **Rust** y **Mojo** integran características funcionales, orientadas a objetos, imperativas y de seguridad concurrente en arquitecturas modernas.
* **Referencias normalizadas:** Bibliografía técnica y académica verificada en formato **APA 7ma edición** con enlaces directos, incluyendo el texto guía [compiladores-e-interpretes-teoria-y-practica.pdf](compiladores-e-interpretes-teoria-y-practica.pdf) (Alfonseca Moreno et al., 2006).

---

## 💻 Entornos, Compilación y Ejecución de Benchmarking (Actividad II — Integrante 2)

> *Sección reservada para que el **Integrante 2** documente el algoritmo seleccionado, los requisitos de versión (`R`, `Python`, `Rust/Cargo`, `Mojo`), las especificaciones del hardware de prueba y los comandos exactos de compilación y ejecución reproducible.*

* `[ ]` Especificar algoritmo de procesamiento intensivo y parámetros de entrada.
* `[ ]` Documentar comandos de ejecución para `actividad_2_benchmarking/r/`.
* `[ ]` Documentar comandos de ejecución para `actividad_2_benchmarking/python/`.
* `[ ]` Documentar comandos de compilación (`cargo build --release`) y ejecución para `actividad_2_benchmarking/rust/`.
* `[ ]` Documentar comandos de compilación y ejecución para `actividad_2_benchmarking/mojo/`.
* `[ ]` Enlazar resultados finales en `actividad_2_benchmarking/resultados/tabla_comparativa.md`.

---

## 📄 Documentos de Investigación (`docs/`)

1. [01_marco_teorico_paradigmas.md](docs/01_marco_teorico_paradigmas.md) — **Integrante 1** *(Disponible)*
2. [02_estudio_morfosintactico.md](docs/02_estudio_morfosintactico.md) — **Integrante 3** *(Disponible)*
3. [03_especificacion_dsl.md](docs/03_especificacion_dsl.md) — **Integrante 4** *(Disponible — DSL **DRONEX**, ver también [Actividad 3 DSL/README.md](Actividad%203%20DSL/README.md))*
4. [informe_investigacion.pdf](docs/informe_investigacion.pdf) — **Integrante 1** *(Disponible — Consolidado en formato APA con Actividades I, II-Morfosintaxis y III; pendiente únicamente integrar resultados empíricos de Benchmarking del Integrante 2)*

---

## ✅ Control de Actividades Realizadas

### Integrante 1 — Alexander Fernández (Marco Teórico, Paradigmas, Redacción Central y Normas APA)
* `[x]` Elaborar el marco teórico, matriz descriptiva y convergencia multiparadigma en [01_marco_teorico_paradigmas.md](docs/01_marco_teorico_paradigmas.md) (Actividad I completa).
* `[x]` Redactar Resumen Académico (≤ 300 palabras), Introducción, Conclusiones y Referencias Bibliográficas en formato APA 7ma edición.
* `[x]` Consolidar y exportar [informe_investigacion.pdf](docs/informe_investigacion.pdf) usando la plantilla `Informe.docx`, integrando las secciones de los Integrantes 1, 3 y 4.
* `[x]` Documentar fundamento conceptual y actualizar el control de entregables en [README.md](README.md).
* `[ ]` Incorporar los resultados empíricos finales de Benchmarking del Integrante 2 en la edición final de `informe_investigacion.pdf`.

### Integrante 2 — Joan Rodríguez (Benchmarking y Entorno Práctico de Lenguajes)
* `[ ]` Implementar el algoritmo de procesamiento intensivo, pruebas de rendimiento (ms / MB), especificaciones de hardware y guía de ejecución en `actividad_2_benchmarking/` y `README.md`.

### Integrante 3 — Machalaxk Franco (Análisis Morfosintáctico y Discusión Técnica)
* `[x]` Elaborar análisis morfológico/léxico, gramáticas EBNF, código comparativo (R, Python, Rust, Mojo), discusión técnica y referencias en [02_estudio_morfosintactico.md](docs/02_estudio_morfosintactico.md).

### Integrante 4 — Erick Sumoza (Arquitecto del DSL DRONEX)
* `[x]` Especificar alfabeto, catálogo de tokens, gramática BNF y escenarios operativos A y B del DSL **DRONEX** en [03_especificacion_dsl.md](docs/03_especificacion_dsl.md), [Actividad 3 DSL/README.md](Actividad%203%20DSL/README.md), [escenario_a_evasion.dsl](Actividad%203%20DSL/Programas/escenario_a_evasion.dsl) y [escenario_b_entrega.dsl](Actividad%203%20DSL/Programas/escenario_b_entrega.dsl).

---

## ✒️ Autores (Algorithm Architects)

* **Alexander Fernández** — C.I: 30.746.888 *(Integrante 1: Paradigmas, Marco Teórico, Redacción Central, Normas APA e Informe Consolidado)*
* **Erick Sumoza** — C.I: 26.262.467 *(Integrante 4: Arquitecto del DSL DRONEX y Escenarios Operativos A y B)*
* **Machalaxk Franco** — C.I: 30.365.867 *(Integrante 3: Análisis Morfosintáctico, Estudio Léxico y Discusión Técnica)*
* **Joan Rodríguez** — C.I: 31.058.697 *(Integrante 2: Benchmarking y Entorno Práctico de Lenguajes — Pendiente por integrar)*

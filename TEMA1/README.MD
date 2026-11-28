# Tema 1: Decompiladores, Herramientas de Análisis Binario e Ingeniería Inversa

**Asignatura:** Lenguajes y Compiladores  
**Institución:** Universidad Nacional Experimental de Guayana (UNEG) — Vicerrectorado Académico  
**Carrera:** Ingeniería en Informática (Semestre VII - Sección 1 y 3)  
**Profesor:** Msc. Félix Márquez  

---

## 📋 Descripción del Proyecto

Este repositorio contiene los entregables del **Tema 1**, estructurados en dos componentes principales:
1. **Informe Teórico-Analítico:** Un examen exhaustivo sobre la evolución de la ingeniería inversa, decompilación estrucutrada, ecosistemas de análisis de binarios (Ghidra vs. IDA Pro), marco ético/legal (Doctrina de Uso Legítimo, *Clean Room*) y la transición paradigmática hacia la automatización con Inteligencia Artificial (LLMs, protocolo MCP).
2. **Reto Evaluado (DSL de Donaciones Comunitarias):** Implementación modular en Python de un intérprete de comandos simples para la gestión transparente de inventarios de insumos comunitarios en situaciones de contingencia.

---

## 📁 Estructura del Repositorio (`TEMA 1`)

```text
TEMA 1/
├── Diapositivas.pdf
├── Enlace_de_Defensa.txt
├── Informe Algorithm Architects.pdf # Informe técnico completo en formato PDF
├── modulo1_parser.py                # Módulo 1: Analizador Léxico-Sintáctico (Lexer/Parser)
├── modulo2_stock.py                 # Módulo 2: Subsistema Transaccional (AGREGAR / ENTREGAR)
├── modulo3_consultas.py             # Módulo 3: Motor de Consultas, Umbrales y Alertas
├── modulo4_repl.py                  # Módulo 4: Persistencia (JSON/CSV) y Bucle REPL
├── main.py                          # Punto de entrada principal y enrutador del sistema
└── README.md                        # Documentación general y guía de pruebas
```

---

## 💻 Especificaciones Técnicas del Reto

El intérprete implementa un **Lenguaje de Dominio Específico (DSL)** acotado bajo Notación EBNF determinista $LL(1)$.

### Comandos Soportados:
* `AGREGAR <insumo> <cantidad>`: Registra la entrada de insumos al inventario.
* `ENTREGAR <insumo> <cantidad>`: Registra la salida de insumos (con validación de no-negatividad y *hook* síncrono de alerta).
* `CONSULTAR [insumo]`: Consulta el balance global $O(n)$ o la disponibilidad de un recurso específico $O(1)$.
* `DEFINIR_MIN <insumo> <umbral>`: Establece el punto de reorden / umbral crítico (aplica auto-registro).
* `ALERTAS`: Filtra los recursos que se encuentran en o por debajo de su nivel crítico $O(n)$.
* `AYUDA`: Despliega el manual de uso del sistema.
* `SALIR`: Guarda el estado en disco de forma atómica y cierra la sesión.

---

## 🛠️ Requisitos de Ejecución

* **Python:** Versión 3.8 o superior.
* **Dependencias externas:** Ninguna (utiliza exclusivamente librerías estándar de Python: `json`, `csv`, `os`, `re`).

---

## 🚀 Guía de Pruebas de los Códigos Fuente

### Opción 1: Modo Interactivo (Bucle REPL)

1. Abre una terminal dentro del directorio `TEMA 1`.
2. Ejecuta el archivo principal:
   ```bash
   python main.py
   ```
3. Introduce la siguiente batería de comandos para validar cada subsistema:

```text
donaciones> AYUDA
donaciones> AGREGAR arroz 50
donaciones> DEFINIR_MIN arroz 20
donaciones> CONSULTAR arroz
donaciones> ENTREGAR arroz 35
```
> **Nota:** Al ejecutar `ENTREGAR arroz 35`, el *hook* del Módulo 3 detectará automáticamente que el stock cayó a 15 (menor al umbral 20) y mostrará una **ALERTA AUTOMÁTICA** en tiempo real.

```text
donaciones> ALERTAS
donaciones> CONSULTAR
donaciones> AGREGAR leche -10    <-- Retorna error de rango
donaciones> DONAR arroz 20       <-- Retorna error sintáctico
donaciones> SALIR
```

4. Tras ejecutar `SALIR`, comprueba que se hayan generado en la carpeta los archivos `inventario.json` e `inventario.csv`.

---

### Opción 2: Prueba Automatizada de una sola línea (CLI Test)

Puedes ejecutar la batería completa de validación mediante un solo comando en tu consola:

```bash
python -c "import io, sys, main; sys.stdin = io.StringIO('AYUDA\nAGREGAR arroz 50\nDEFINIR_MIN arroz 20\nCONSULTAR arroz\nENTREGAR arroz 35\nALERTAS\nAGREGAR leche -10\nSALIR\n'); main.iniciar_repl(main.analizar_entrada, main.despachar_operacion)"
```

---

## 📄 Guía de Lectura del Informe (`Informe Algorithm Architects.pdf`)

El documento en PDF se estructura conforme a los lineamientos académicos de la materia:

1. **Introducción:** Abstracción de compiladores, pérdida irreversible de metadatos semánticos e importancia de la decompilación.
2. **Decompilación en el Ciclo de Vida:** Comparativa entre desensamblado tradicional y decompilación estructurada.
3. **Ghidra vs. IDA Pro:** Análisis comparativo de licencias, arquitecturas soportadas, extensión via Python/Java e integración con agentes de IA (Gepetto, GhidraInsight, MCP).
4. **Ciberseguridad Defensiva:** Auditorías CVE (*tainted data*), detección de supply-chain attacks, firmwares críticos (SCADA/MedTech) y parcheo binario directo (Binary Patching).
5. **Marco Ético y Legal:** Doctrina de Uso Legítimo (*Sega v. Accolade*, *Google v. Oracle*), metodología de Sala Limpia (*Clean Room Design*) y Divulgación Responsable.
6. **Transición Paradigmática hacia la IA:** Análisis comparativo del método tradicional vs. automatización con LLMs (LLM4Decompile, DecompileBench), límites de alucinaciones y persistencia de técnicas antianálisis.
7. **Reto Evaluado:** Especificación del DSL, gramática EBNF, tablas de complejidad $O(1)$ vs $O(n)$ e implementación limpia de los 4 módulos de donaciones.
8. **Referencias Bibliográficas:** Citas académicas en formato APA 7ma edición.

---

## ✒️ Autores (Algorithm Architects)

* **Erick Sumoza** — C.I: 26.262.467
* **Machalaxk Franco** — C.I: 30.365.867
* **Joan Rodríguez** — C.I: 31.058.697
* **Alexander Fernández** — C.I: 30.746.888

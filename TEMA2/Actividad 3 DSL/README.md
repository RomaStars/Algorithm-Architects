# Actividad III: Diseño de un DSL para Sistemas Ciberfísicos de Vuelo y Control de Drones (DRONEX)

**Proyecto:** DSL para Sistemas Ciberfísicos de Vuelo y Control de Drones (HMI y Supervisión Autónoma)  
**Rol:** Erick Sumoza — Arquitecto del DSL  

## Introducción

Este documento reúne la especificación léxica, el catálogo de tokens, la gramática formal en notación BNF y las instrucciones de validación léxica de **DRONEX**, un Lenguaje de Dominio Específico (DSL) imperativo-reactivo diseñado para especificar misiones de vuelo autónomo y supervisión mediante Interfaz Hombre-Máquina (HMI) sobre sistemas ciberfísicos de drones multirotor. Su propósito es ofrecer una abstracción segura y explícita sobre los subsistemas del *flight controller* (propulsión BLDC, telemetría IMU/GNSS/LiDAR, gestión de batería LiPo, sensores de proximidad y carga útil), sirviendo como referencia técnica para la actividad y los programas de ejemplo del lenguaje.

---

## Parte I: Especificación Léxica y de Tokens

### 1. Planteamiento Operativo del DSL (DRONEX)

**DRONEX** es un Lenguaje de Dominio Específico (DSL) imperativo-reactivo de alto nivel diseñado para especificar misiones de vuelo autónomo y supervisión mediante Interfaz Hombre-Máquina (HMI) sobre un sistema ciberfísico de drones multirotor. Abstrae las llamadas de bajo nivel hacia el *flight controller* (propulsión BLDC, telemetría IMU/GNSS/LiDAR, gestión de batería LiPo, sensores de proximidad y carga útil) mediante primitivas seguras y explícitas.

---

### 2. Alfabeto ($\Sigma$) y Elementos Irrelevantes

* **Alfabeto de entrada ($\Sigma$):** Conjunto de caracteres ASCII imprimibles, espacios en blanco y saltos de línea utilizados en el código fuente
  * **Letras:** `[a-zA-Z]`
  * **Dígitos:** `[0-9]`
  * **Guion bajo:** `_`
  * **Símbolos y delimitadores:** `(`, `)`, `,`, `;`, `=`, `+`, `-`, `*`, `/`, `<`, `<=`, `>`, `>=`, `==`, `!=`, `&&`, `||`, `!`, `{`, `}`, `"`
* **Elementos irrelevantes (descartados por el analizador léxico):**
  * **Espacios en blanco, tabulaciones y saltos de línea:** `[ \t\r\n]+` actúan como separadores de lexemas; **no** poseen valor semántico de indentación. Los bloques y sentencias emplean delimitadores explícitos (`{`, `}`, `;` y palabras clave de cierre como `fin_si` y `fin_mientras`)
  * **Comentarios de línea:** `//[^\r\n]*` (ignorados hasta el fin de línea)
  * **Comentarios de bloque:** `/\*([^*]|\*+[^*/])*\*+/` (ignorados hasta el cierre `*/`)

---

### 3. Reglas de Precedencia Léxica y Desambiguación

1. **Coincidencia más larga (*maximal munch*):** El autómata léxico consume el lexema válido más largo posible (por ejemplo, `<=` se reconoce como operador menor o igual y no como `<` seguido de `=`).
2. **Palabras reservadas vs. identificadores:** Todo lexema que coincida con `[a-zA-Z_][a-zA-Z0-9_]*` se consulta primero en la tabla de palabras reservadas/primitivas. Si existe en dicha tabla, se emite su token específico; de lo contrario, se clasifica como `TK_ID`. Esto impide usar palabras reservadas o primitivas como nombres de variables o *waypoints*.

---

### 4. Catálogo de Tokens Válidos

#### 4.1 Palabras reservadas de estructura y control

| Token | Lexema | Descripción |
| :--- | :--- | :--- |
| `TK_MISION` | `mision` | Declara el bloque principal de una misión de vuelo |
| `TK_SI` | `si` | Inicio de condición principal |
| `TK_ENTONCES` | `entonces` | Introduce el cuerpo de una rama condicional |
| `TK_SINO_SI` | `sino_si` | Condición alternativa secuencial |
| `TK_SINO` | `sino` | Rama por defecto cuando ninguna condición previa se cumple |
| `TK_FIN_SI` | `fin_si` | Delimitador de cierre explícito del condicional |
| `TK_MIENTRAS` | `mientras` | Inicio de bucle iterativo controlado por condición |
| `TK_HACER` | `hacer` | Introduce el cuerpo del bucle `mientras` |
| `TK_FIN_MIENTRAS` | `fin_mientras` | Delimitador de cierre explícito del bucle |
| `TK_BOOL_TRUE` | `verdadero` | Literal booleano verdadero |
| `TK_BOOL_FALSE` | `falso` | Literal booleano falso |

#### 4.2 Palabras clave de primitivas físicas y telemetría

| Token | Lexema | Descripción |
| :--- | :--- | :--- |
| `TK_ARMAR` | `armar_motores` | Habilita la potencia de los motores BLDC |
| `TK_DESARMAR` | `desarmar_motores` | Deshabilita la potencia de los motores BLDC de forma segura |
| `TK_DESPEGAR` | `despegar` | Ordena ascenso vertical hasta la altitud indicada (m) |
| `TK_ATERRIZAR` | `aterrizar_seguro` | Ejecuta descenso controlado y toma de tierra segura |
| `TK_MOVER_A` | `mover_a` | Desplaza el dron hacia coordenadas/vector `(x, y, z)` |
| `TK_ASCENDER_REL` | `ascender_relativo` | Aplica un incremento vertical compensatorio en metros |
| `TK_LEER_ALTITUD` | `leer_altitud` | Consulta la altitud actual (IMU/barómetro/LiDAR, en m) |
| `TK_LEER_BATERIA` | `leer_bateria` | Consulta el porcentaje restante de batería LiPo (`0.0`–`100.0`) |
| `TK_DIST_OBSTACULO` | `distancia_obstaculo` | Consulta distancia al obstáculo más cercano (en m) |
| `TK_LECTURA_ESTABLE` | `lectura_estable` | Verifica estabilidad de sensores y actitud (`verdadero`/`falso`) |
| `TK_RTL` | `activar_retorno_base` | Activa el modo de retorno automático a la base (RTL) |
| `TK_LIBERAR_CARGA` | `liberar_carga` | Acciona el mecanismo de liberación de carga útil |
| `TK_ACTIVAR_BALIZA` | `activar_baliza` | Enciende la baliza de señalización/emergencia |
| `TK_REGISTRAR` | `registrar_evento` | Envía un mensaje de auditoría/telemetría a la HMI |

#### 4.3 Identificadores y literales

| Token | Expresión Regular | Ejemplos Válidos |
| :--- | :--- | :--- |
| `TK_ID` | `[a-zA-Z_][a-zA-Z0-9_]*` (excluyendo reservados/primitivas) | `bateria_critica`, `dist_obs`, `destino_x`, `wp_siguiente` |
| `TK_NUM_DECIMAL` | `[0-9]+\.[0-9]+([eE][+-]?[0-9]+)?(m\|%)?` | `3.5`, `18.0`, `120.5`, `10.0m`, `25.0%` |
| `TK_NUM_ENTERO` | `[0-9]+(m\|%)?` | `0`, `18`, `100`, `15m`, `20%` |
| `TK_CADENA` | `"([^"\\\r\n]|\\.)*"` | `"Bateria critica: activando RTL"`, `"Entrega completada"` |
| `TK_BOOL` | `verdadero\|falso` | `verdadero`, `falso` |

#### 4.4 Operadores y delimitadores

| Categoría | Token | Lexema |
| :--- | :--- | :--- |
| Asignación | `TK_ASIG` | `=` |
| Aritméticos | `TK_MAS`, `TK_MENOS`, `TK_MULT`, `TK_DIV` | `+`, `-`, `*`, `/` |
| Relacionales | `TK_MENOR`, `TK_MENOR_IG`, `TK_MAYOR`, `TK_MAYOR_IG`, `TK_IGUAL`, `TK_DISTINTO` | `<`, `<=`, `>`, `>=`, `==`, `!=` |
| Lógicos | `TK_Y_LOG`, `TK_O_LOG`, `TK_NO_LOG` | `&&`, `||`, `!` |
| Delimitadores | `TK_LPAR`, `TK_RPAR`, `TK_LLAVE_IZQ`, `TK_LLAVE_DER`, `TK_COMA`, `TK_PYC` | `(`, `)`, `{`, `}`, `,`, `;` |

---

## Parte II: Gramática Formal y Jerarquía Sintáctica

### 1. Gramática Independiente del Contexto (Notación BNF)

Sea $G = (V_N, V_T, P, S)$ la gramática formal de **DRONEX**, donde $S = \langle \text{programa} \rangle$:

```bnf
<programa>          ::= <mision> <EOF>

<mision>            ::= "mision" <ID> "{" <lista_sentencias> "}"

<lista_sentencias>  ::= <sentencia> <lista_sentencias>
                      | ε

<sentencia>         ::= <asignacion> ";"
                      | <llamada_primitiva> ";"
                      | <condicional> ";"
                      | <bucle_mientras> ";"

<asignacion>        ::= <ID> "=" <expresion>

<condicional>       ::= "si" <expresion> "entonces" <lista_sentencias>
                        <lista_sino_si>
                        <rama_sino>
                        "fin_si"

<lista_sino_si>     ::= "sino_si" <expresion> "entonces" <lista_sentencias> <lista_sino_si>
                      | ε

<rama_sino>         ::= "sino" <lista_sentencias>
                      | ε

<bucle_mientras>    ::= "mientras" <expresion> "hacer" <lista_sentencias> "fin_mientras"

<llamada_primitiva> ::= <primitiva_sin_args> "(" ")"
                      | <primitiva_1_arg> "(" <expresion> ")"
                      | <primitiva_3_args> "(" <expresion> "," <expresion> "," <expresion> ")"

<primitiva_sin_args>::= "armar_motores"
                      | "desarmar_motores"
                      | "aterrizar_seguro"
                      | "leer_altitud"
                      | "leer_bateria"
                      | "distancia_obstaculo"
                      | "lectura_estable"
                      | "activar_retorno_base"
                      | "liberar_carga"
                      | "activar_baliza"

<primitiva_1_arg>   ::= "despegar"
                      | "ascender_relativo"
                      | "registrar_evento"

<primitiva_3_args>  ::= "mover_a"

(* Jerarquía de expresiones y precedencia de operadores *)
<expresion>         ::= <exp_or>

<exp_or>            ::= <exp_and> ( "||" <exp_and> )*

<exp_and>           ::= <exp_igualdad> ( "&&" <exp_igualdad> )*

<exp_igualdad>      ::= <exp_relacional> ( ( "==" | "!=" ) <exp_relacional> )*

<exp_relacional>    ::= <exp_aditiva> ( ( "<" | "<=" | ">" | ">=" ) <exp_aditiva> )*

<exp_aditiva>       ::= <exp_multiplicativa> ( ( "+" | "-" ) <exp_multiplicativa> )*

<exp_multiplicativa>::= <exp_unaria> ( ( "*" | "/" ) <exp_unaria> )*

<exp_unaria>        ::= ( "!" | "-" ) <exp_unaria>
                      | <primario>

<primario>          ::= <NUM_ENTERO>
                      | <NUM_DECIMAL>
                      | <CADENA>
                      | "verdadero"
                      | "falso"
                      | <ID>
                      | <llamada_primitiva>
                      | "(" <expresion> ")"
```

---

## Parte III: Validación Léxica de Programas (`validar_lexico.py`)

El directorio de la **Actividad III** incluye el script `validar_lexico.py`, un analizador léxico de verificación implementado en Python estándar (sin dependencias externas) que comprueba que los programas escritos en **DRONEX** cumplan estrictamente con las expresiones regulares, el principio de coincidencia más larga (*maximal munch*) y la tabla de palabras reservadas y primitivas definidas en la Parte I.

### 1. Requisitos y Estructura Esperada

* **Intérprete:** Python 3.8 o superior.
* **Ubicación relativa de archivos:** El script debe ejecutarse desde la carpeta raíz de la Actividad III (`Actividad 3 DSL/`), donde se encuentran el validador y la subcarpeta `Programas/`:

```text
Actividad 3 DSL/
├── README.md
├── validar_lexico.py
└── Programas/
    ├── escenario_a_evasion.dsl
    └── escenario_b_entrega.dsl
```

### 2. Instrucciones de Ejecución

1. Abre una terminal (PowerShell, CMD, Bash o la terminal integrada de VS Code) y ubícate dentro de la carpeta de la **Actividad III**:

```bash
cd "Actividad 3 DSL"
```

2. Verifica que Python esté disponible en tu entorno:

```bash
python --version
```

3. Ejecuta el validador léxico:

```bash
python validar_lexico.py
```

*(En entornos Linux o macOS donde el comando sea `python3`, ejecuta `python3 validar_lexico.py`).*

### 3. Interpretación de Resultados

* **Validación exitosa:** El script recorre secuencialmente los archivos `Programas/escenario_a_evasion.dsl` y `Programas/escenario_b_entrega.dsl`, descarta espacios en blanco y comentarios (`//` y `/* ... */`), clasifica cada lexema (`KEYWORD`, `TK_ID`, literales, operadores y delimitadores) e imprime el conteo total de tokens válidos reconocidos:

```text
Programas/escenario_a_evasion.dsl: OK (126 tokens reconocidos)
Programas/escenario_b_entrega.dsl: OK (162 tokens reconocidos)
```

* **Detección de errores léxicos:** Si algún programa contiene un carácter fuera del alfabeto $\Sigma$ o un lexema mal formado (por ejemplo, una cadena sin cerrar o un símbolo inválido), el analizador detiene la ejecución y lanza una excepción `SyntaxError` indicando el archivo y el fragmento exacto donde ocurrió el fallo.

> **Nota:** `validar_lexico.py` verifica la validez **léxica** (nivel regular / Tipo 3 de Chomsky) de los programas `.dsl`. Para validar nuevos archivos de prueba, basta con agregar sus rutas a la lista de inspección dentro de `validar_lexico.py`.
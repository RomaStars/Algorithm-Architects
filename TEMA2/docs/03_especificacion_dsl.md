# 3.3. Actividad III: Diseño de un Lenguaje de Dominio Específico (DSL) para Sistemas Ciberfísicos de Vuelo y Control de Drones — DRONEX

**Autor / Responsable:** Integrante 4 (Erick Sumoza)  
**Asignatura:** Lenguaje y Compiladores — UNEG  

---

## 1. Planteamiento del Problema HMI y Supervisión Autónoma

En los entornos operativos contemporáneos de sistemas ciberfísicos (CPS), la supervisión autónoma de vehículos aéreos no tripulados (UAV / drones) exige una capa de abstracción de software que garantice tanto el determinismo temporal como la seguridad física operacional (*safety-critical systems*). El desarrollo directo sobre controladores de vuelo de bajo nivel mediante lenguajes imperativos tradicionales (C/C++) expone a los operadores y desarrolladores de misiones a riesgos de desbordamientos de memoria, manejo inapropiado de estados de motor y una alta complejidad léxica para definir maniobras dinámicas.

Para solventar esta problemática en interfaces Hombre-Máquina (HMI), se diseña **DRONEX**, un Lenguaje de Dominio Específico (DSL) de alto nivel, imperativo-reactivo, concebido para la programación segura y expresiva de rutas de inspección, evasión de obstáculos en tiempo real y logística de entrega de carga útil.

---

## 2. Descripción Formal del Sistema Físico Simulado

El lenguaje **DRONEX** interactúa con la infraestructura de hardware y sensores mediante un *driver* de abstracción de interfaz física (*Flight Controller Layer*) compuesto por cinco subsistemas integrados:

1. **Propulsión y Actuación de Vuelo:** Motores *brushless* (BLDC) controlados por modulación de ancho de pulso (PWM/DShot) y superficies de control para maniobras de despegue vertical, ascenso compensatorio, desplazamiento vectorial tridimensional $(x, y, z)$, estabilización aerodinámica y toma de tierra.
2. **Unidad de Medición Inercial y Posicionamiento (IMU / GNSS / LiDAR):** Sensores de altitud barométrica/láser en metros ($m$), posicionamiento por coordenadas relativas/geográficas, actitud espacial (*yaw/pitch/roll*) y estimación vectorial de velocidad.
3. **Telemetría Energética (Batería LiPo):** Módulo de supervisión en tiempo real de porcentaje de carga ($0.0\%$ a $100.0\%$), diferencial de voltaje entre celdas y estado térmico del pack de energía para prevenir fallos críticos en vuelo.
4. **Sensores de Proximidad y Proyección de Rango:** Dispositivos ultrasónicos y sensores de distancia ópticos/LiDAR que entregan la distancia mínima al obstáculo dinámico o estático más cercano en metros ($m$) y su vector de riesgo.
5. **Carga Útil y Actuadores de Misión:** Mecanismo electromecánico de sujeción/liberación de paquetes, sensores térmicos/ópticos de auditoría y baliza de señalización de emergencia.

---

## 3. Especificación Formal de Componentes Léxicos y Sintácticos

### 3.1. Alfabeto y Reglas Léxicas

El analizador léxico (*scanner*) de **DRONEX** opera sobre el alfabeto ASCII $\Sigma$. Se descartan de forma explícita los elementos irrelevantes (espacios en blanco `\t\r\n`, comentarios de línea `//` y comentarios multilínea `/* ... */`), adoptando delimitadores explícitos de sentencia (`;`) y bloques delimitados por llaves (`{`, `}`) o palabras de cierre (`fin_si`, `fin_mientras`).

#### Reglas de Desambiguación Léxica:
1. **Coincidencia Máxima (*Maximal Munch*):** El autómata finito determinista consume la secuencia más larga de caracteres que concuerde con una expresión regular (por ejemplo, reconocemos `>=` como `TK_MAYOR_IG` en lugar de `>` seguido de `=`).
2. **Prioridad de Palabras Reservadas:** Todo token identificador que concuerde con la expresión `[a-zA-Z_][a-zA-Z0-9_]*` se busca primero en el diccionario de palabras reservadas e identificadores de primitivas; de no encontrarse, se clasifica como `TK_ID`.

#### Catálogo Integrado de Tokens Válidos:
* **Estructura y Control:** `mision`, `si`, `entonces`, `sino_si`, `sino`, `fin_si`, `mientras`, `hacer`, `fin_mientras`.
* **Primitivas de Vuelo y Lectura Físico-Sensorial:** `armar_motores`, `desarmar_motores`, `despegar`, `aterrizar_seguro`, `mover_a`, `ascender_relativo`, `leer_altitud`, `leer_bateria`, `distancia_obstaculo`, `lectura_estable`, `activar_retorno_base`, `liberar_carga`, `activar_baliza`, `registrar_evento`.
* **Literales:** `TK_NUM_ENTERO` (`[0-9]+`), `TK_NUM_DECIMAL` (`[0-9]+\.[0-9]+`), `TK_CADENA` (`"..."`), `TK_BOOL` (`verdadero` | `falso`).
* **Operadores y Delimitadores:** Relacionales (`<`, `<=`, `>`, `>=`, `==`, `!=`), Lógicos (`&&`, `||`, `!`), Aritméticos (`+`, `-`, `*`, `/`), Asignación (`=`), Puntuación (`(`, `)`, `{`, `}`, `,`, `;`).

---

### 3.2. Gramática Formal Independiente del Contexto (BNF)

La sintaxis del lenguaje se especifica mediante la siguiente gramática formal en Notación Backus-Naur (BNF), la cual establece una jerarquía estricta de precedencia de operadores para evitar ambigüedades en las comprobaciones del *parser*:

```bnf
<programa>          ::= <mision> <EOF>
<mision>            ::= "mision" <ID> "{" <lista_sentencias> "}"
<lista_sentencias>  ::= <sentencia> <lista_sentencias> | ε

<sentencia>         ::= <asignacion> ";"
                      | <llamada_primitiva> ";"
                      | <condicional> ";"
                      | <bucle_mientras> ";"

<asignacion>        ::= <ID> "=" <expresion>

<condicional>       ::= "si" <expresion> "entonces" <lista_sentencias>
                        <lista_sino_si>
                        <rama_sino>
                        "fin_si"

<lista_sino_si>     ::= "sino_si" <expresion> "entonces" <lista_sentencias> <lista_sino_si> | ε
<rama_sino>         ::= "sino" <lista_sentencias> | ε

<bucle_mientras>    ::= "mientras" <expresion> "hacer" <lista_sentencias> "fin_mientras"

<llamada_primitiva> ::= <primitiva_sin_args> "(" ")"
                      | <primitiva_1_arg> "(" <expresion> ")"
                      | <primitiva_3_args> "(" <expresion> "," <expresion> "," <expresion> ")"

<primitiva_sin_args>::= "armar_motores" | "desarmar_motores" | "aterrizar_seguro"
                      | "leer_altitud" | "leer_bateria" | "distancia_obstaculo"
                      | "lectura_estable" | "activar_retorno_base"
                      | "liberar_carga" | "activar_baliza"

<primitiva_1_arg>   ::= "despegar" | "ascender_relativo" | "registrar_evento"
<primitiva_3_args>  ::= "mover_a"

(* Jerarquía de precedencia de expresiones *)
<expresion>         ::= <exp_or>
<exp_or>            ::= <exp_and> ( "||" <exp_and> )*
<exp_and>           ::= <exp_igualdad> ( "&&" <exp_igualdad> )*
<exp_igualdad>      ::= <exp_relacional> ( ( "==" | "!=" ) <exp_relacional> )*
<exp_relacional>    ::= <exp_aditiva> ( ( "<" | "<=" | ">" | ">=" ) <exp_aditiva> )*
<exp_aditiva>       ::= <exp_multiplicativa> ( ( "+" | "-" ) <exp_multiplicativa> )*
<exp_multiplicativa>::= <exp_unaria> ( ( "*" | "/" ) <exp_unaria> )*
<exp_unaria>        ::= ( "!" | "-" ) <exp_unaria> | <primario>
<primario>          ::= <NUM_ENTERO> | <NUM_DECIMAL> | <CADENA> | "verdadero" | "falso" | <ID> | <llamada_primitiva> | "(" <expresion> ")"
```

---

## 4. Programas Operativos Demostrativos

### 4.1. Escenario Operativo A: Evasión Dinámica de Obstáculos y Gestión Crítica de Batería en Ruta

El programa ejecuta un bucle continuo de patrulla. En cada iteración evalúa de manera reactiva el sensor de proximidad y la telemetría energética. Si la batería decae por debajo del umbral crítico ($18.0\%$), la misión cancela la ruta ordinaria, activa el retorno automático a base (RTL) y rompe el ciclo de vuelo. Ante la presencia de obstáculos menores a $3.5\,m$, aplica una maniobra de ascenso compensatorio y desvío vectorial:

```dronex
// Escenario A: Patrulla con evasion de obstaculos y control critico de bateria
mision patrulla_segura {
    umbral_obstaculo = 3.5;
    bateria_critica = 18.0;
    mision_activa = verdadero;
    retorno_activado = falso;

    armar_motores();
    despegar(10.0);
    registrar_evento("Patrulla iniciada a 10m");

    mientras mision_activa && !retorno_activado hacer
        bateria_actual = leer_bateria();
        dist_obs = distancia_obstaculo();

        si bateria_actual < bateria_critica entonces
            registrar_evento("ALERTA: Bateria critica, abortando patrulla y activando RTL");
            activar_retorno_base();
            retorno_activado = verdadero;
            mision_activa = falso;
        sino_si dist_obs < umbral_obstaculo entonces
            registrar_evento("Obstaculo cercano detectado; maniobra de evasion");
            ascender_relativo(3.0);
            mover_a(15.0, 10.0, 13.0);
        sino
            mover_a(20.0, 15.0, 10.0);
        fin_si;
    fin_mientras;

    si !retorno_activado entonces
        aterrizar_seguro();
        desarmar_motores();
    fin_si;
}
```

---

### 4.2. Escenario Operativo B: Misión de Entrega / Respuesta en Entorno Variable

El programa evalúa de forma previa las condiciones de seguridad en rampa de despegue (batería $\ge 35\%$, área despejada $> 4\,m$ y estabilidad IMU). Al llegar al destino objetivo, realiza una reevaluación estricta de telemetría en ruta antes de accionar el servomecanismo de liberación de la carga útil. Si se detectan imprevistos en ruta, ejecuta un plan alternativo de retorno y desarmado seguro, garantizando que el vehículo nunca permanezca con motores armados indebidamente:

```dronex
// Escenario B: Mision de entrega con pre-chequeo, aproximacion y plan alternativo
mision entrega_paquete {
    destino_x = 120.0;
    destino_y = 85.0;
    altitud_objetivo = 25.0;
    bateria_minima_despegue = 35.0;
    margen_seguridad_bat = 20.0;
    umbral_prox = 4.0;

    bat_inicial = leer_bateria();
    obs_inicial = distancia_obstaculo();
    estabilidad_ok = lectura_estable();

    si bat_inicial >= bateria_minima_despegue && obs_inicial > umbral_prox && estabilidad_ok entonces
        armar_motores();
        despegar(altitud_objetivo);
        mover_a(destino_x, destino_y, altitud_objetivo);

        bat_en_ruta = leer_bateria();
        obs_en_ruta = distancia_obstaculo();
        estabilidad_ruta = lectura_estable();

        si bat_en_ruta >= margen_seguridad_bat && obs_en_ruta > umbral_prox && estabilidad_ruta entonces
            liberar_carga();
            activar_baliza();
            registrar_evento("Carga entregada; avanzando a siguiente punto");
            mover_a(140.0, 100.0, altitud_objetivo);
            aterrizar_seguro();
            desarmar_motores();
        sino
            registrar_evento("Condicion adversa en ruta: ejecutando plan alternativo RTL");
            activar_retorno_base();
            aterrizar_seguro();
            desarmar_motores();
        fin_si;
    sino
        registrar_evento("Condiciones iniciales inseguras: mision cancelada sin armar motores");
    fin_si;
}
```

---

## 5. Análisis Técnico e Implicaciones para la Compilación

El diseño de **DRONEX** demuestra de forma práctica cómo la especificación formal de gramáticas independientes del contexto (Tipo 2 de Chomsky) y autómatas de estado finito determinista (para análisis morfológico) permiten abstraer dominios físicos de alta complejidad en lenguajes limpios, mantenibles y orientados a la prevención de errores operacionales.

Al compilar o interpretar **DRONEX** mediante procesadores de lenguaje (tales como *Flex/Bison* o compiladores dedicados en C/Rust), las primitivas de vuelo y lectura sensorial se traducen directamente a cuádruplas o llamadas de la API embebida del controlador de vuelo (p. ej., *MAVLink* o *PX4 Autopilot*). Esto garantiza verificaciones semánticas estrictas en tiempo de compilación (como la verificación de tipos y accesibilidad de variables) antes de transferir instrucciones críticas a los actuadores físicos del dron.
# Tema 2: Los Lenguajes de Programación — Marco Teórico, Paradigmas y Fundamentación Académica

**Universidad Nacional Experimental de Guayana (UNEG)**  
**Vicerrectorado Académico — Coordinación de Ingeniería en Informática**  
**Asignatura:** Lenguajes y Compiladores (2026-II) — Sección 01  
**Docente:** Msc. Félix Márquez (`fmarquez@e.uneg.edu.ve`)  
**Grupo:** Algorithm Architects  
**Responsable de este documento (Integrante 1):** Alexander Fernández (C.I: 30.746.888)

---

## 1. Resumen Académico

> **Nota de integración (Integrante 1):** Este resumen cumple estrictamente el límite máximo de **300 palabras**. Los corchetes marcados como `[PENDIENTE ...]` deben completarse con los datos empíricos finales del Integrante 2 y el nombre definitivo del DSL del Integrante 4 antes de exportar `informe_investigacion.pdf`.

El presente estudio analiza los lenguajes de programación desde la perspectiva de la ingeniería de compiladores, comprendiéndolos no como herramientas sintácticas estáticas, sino como artefactos de software cuya arquitectura léxica, morfológica y sintáctica determina directamente su expresividad, seguridad operacional y desempeño computacional. En primer lugar, se construye una matriz descriptiva y crítica que contrasta los paradigmas imperativo/estructural, orientado a objetos, funcional, lógico/declarativo y concurrente basado en actores, examinando además la convergencia multiparadigma en ecosistemas contemporáneos. En segundo lugar, se evalúan comparativamente cuatro entornos tecnológicamente divergentes —**R**, **Python**, **Rust** y **Mojo**— mediante análisis morfosintáctico formal y pruebas empíricas de benchmarking sobre un algoritmo de procesamiento intensivo (`[PENDIENTE INTEGRANTE 2: nombre del algoritmo]`). Los resultados experimentales contrastan el costo de ejecución de entornos interpretados frente a compilación nativa basada en LLVM y MLIR, evidenciando `[PENDIENTE INTEGRANTE 2: resumen de tiempos promedio en ms y consumo pico de memoria en MB]`. Finalmente, como síntesis aplicada de diseño lingüístico, se propone la especificación léxica, gramatical y operativa de `[PENDIENTE INTEGRANTE 4: nombre del DSL]`, un Lenguaje de Dominio Específico (DSL) orientado a sistemas ciberfísicos de vuelo y control autónomo de drones, validado mediante dos programas de misión para evasión dinámica de obstáculos, gestión crítica de batería y respuesta en entornos variables. En conjunto, la investigación demuestra cómo las decisiones de diseño en las etapas tempranas de un lenguaje gobiernan tanto las optimizaciones del compilador como la confiabilidad de sistemas críticos.

---

## 2. Introducción

En los cursos introductorios de programación, el lenguaje suele asumirse como un medio transparente para traducir lógica algorítmica hacia instrucciones ejecutables. No obstante, desde la óptica de la teoría de lenguajes y compiladores, todo lenguaje de programación es un producto de ingeniería formalmente especificado. Cada decisión adoptada por sus diseñadores —desde cómo se delimita un bloque hasta el modelo de gestión de memoria y estado— impone restricciones estrictas sobre el analizador léxico, el analizador sintáctico, el verificador semántico y el generador de código objeto.

Para estudiar esta infraestructura lingüística de manera rigurosa —siguiendo la arquitectura de procesadores de lenguaje formalizada por Alfonseca Moreno et al. (2006, Cap. 1, Sec. 1.13)—, conviene distinguir tres mecanismos de traducción (**compiladores**, **intérpretes** y **compiladores-intérpretes** sobre representación intermedia o *bytecode*) y delimitar tres niveles estructurales fundamentales dentro del *front-end* de todo procesador de lenguaje:

1. **Nivel Morfológico:** Define las reglas microestructurales que rigen la formación válida de las unidades sintácticas o *lexemas* (palabras reservadas, identificadores, símbolos simples o dobles y constantes numéricas o literales), incluyendo el alfabeto permitido y la detección temprana de errores morfológicos como símbolos fuera del alfabeto o constantes mal construidas (Alfonseca Moreno et al., 2006, Cap. 3, pp. 65–77).
2. **Nivel Léxico:** Corresponde al proceso de *tokenización* ejecutado por el analizador morfológico o *scanner*, el cual reconoce un subconjunto regular del lenguaje (tipo 3 de Chomsky) mediante expresiones regulares implementadas sobre un Autómata Finito Determinista (AFD), descartando blancos, tabulaciones, saltos de línea y comentarios —o convirtiendo la indentación en tokens estructurales (`INDENT`/`DEDENT`), como ocurre en Python y Mojo—. A diferencia de la tokenización estadística por subpalabras empleada en Modelos de Lenguaje Grande (LLMs), la tokenización en lenguajes formales es determinista, libre de ambigüedad y gobernada por una especificación exacta.
3. **Nivel Sintáctico:** Establece la organización jerárquica de las unidades sintácticas en construcciones válidas de programa (expresiones, sentencias condicionales, bucles y subprogramas) mediante gramáticas independientes del contexto (tipo 2 de Chomsky) expresadas en notación BNF o EBNF y reconocidas por un autómata a pila o *parser* (Alfonseca Moreno et al., 2006, Cap. 1, p. 30; Cap. 4). Todo aquello que excede el plano independiente del contexto —como la declaración previa de identificadores y la concordancia de tipos— pertenece al análisis **semántico**, resuelto mediante la tabla de símbolos y gramáticas de atributos (Cap. 5).

Analizar la eficiencia estructural del software en la actualidad exige conectar estos tres niveles formales con la arquitectura de ejecución. Las demandas contemporáneas de cómputo intensivo, inteligencia artificial y sistemas ciberfísicos han hecho evidente que la sintaxis legible por humanos y el rendimiento cercano al hardware no son metas mutuamente excluyentes, pero su conciliación depende de elecciones profundas en el diseño de tipos, control de memoria y semántica operacional. Este informe articula dicho análisis en tres fases: el estudio comparativo de paradigmas (Actividad I), la evaluación morfosintáctica y empírica de R, Python, Rust y Mojo (Actividad II), y el diseño formal de un DSL para control autónomo de drones (Actividad III).

---

## 3. Desarrollo

### 3.1. Actividad I: Matriz Descriptiva y Análisis Paradigmático

#### 3.1.1. Matriz Descriptiva Comparativa de Paradigmas de Programación

| Dimensión Analítica | Imperativo / Estructural | Orientado a Objetos (POO) | Funcional | Lógico / Declarativo | Concurrente / Basado en Actores |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Modelo computacional subyacente** | Máquina de Von Neumann (modificación secuencial de memoria). | Grafo de objetos con estado interno que colaboran mediante mensajes/métodos. | Cálculo Lambda ($\lambda$): evaluación y composición de funciones matemáticas. | Lógica de predicados de primer orden (resolución sobre cláusulas de Horn). | Modelo de Actores (Hewitt et al., 1973): entidades autónomas asíncronas. |
| **Gestión del estado y memoria** | Estado global y local explícitamente mutable en *stack* y *heap*. | Estado encapsulado dentro de instancias; mutabilidad controlada por métodos. | Inmutabilidad por defecto; estructuras de datos persistentes; transparencia referencial. | Sin estado mutable explícito; variables lógicas ligadas por unificación (*single-assignment*). | Aislamiento estricto (*shared-nothing*): cada actor posee estado privado inaccesible desde fuera. |
| **Flujo de control** | Secuencial explícito: saltos estructurados, condicionales y bucles iterativos. | Invocación de métodos y despacho dinámico (*dynamic dispatch*) polimórfico. | Recursión, funciones de orden superior (`map`, `filter`, `fold`) y evaluación perezosa. | Abstraído totalmente al motor de inferencia (unificación + *backtracking* SLD). | Paso de mensajes asíncronos mediante buzones (*mailboxes*) y cambio de comportamiento local. |
| **Mecanismos de abstracción** | Procedimientos, subrutinas, registros (*structs*) y módulos. | Clases, interfaces, encapsulamiento, herencia y composición. | Funciones de primera clase, clausuras (*closures*), tipos algebraicos y mónadas. | Predicados, hechos, reglas y relaciones simbólicas. | Actores, supervisores, protocolos de mensajes y jerarquías de tolerancia a fallos. |
| **Implicaciones en compilador / runtime** | Optimización agresiva de bucles y registros; dificultado por *aliasing* de punteros. | Tablas virtuales (*vtables*), *inlining* especulativo y recolección de basura o RAII. | Optimización de recursión de cola (*TCO*), *thunks* para pereza, paralelización segura. | Máquina Abstracta de Warren (WAM), indexación de cláusulas y gestión de pila de retroceso. | Planificadores ligeros (*schedulers M:N*), colas sin bloqueo y aislamiento de *heaps* por actor. |
| **Riesgos o compromisos principales** | Efectos colaterales ocultos, errores de punteros y condiciones de carrera. | Jerarquías rígidas (clase base frágil) e indirección de memoria en caché. | Sobrecosto de memoria por copias/thunks si no hay optimización; curva conceptual. | Explosión combinatoria en el espacio de búsqueda si el orden de reglas no se cuida. | Latencia por serialización/copia de mensajes; complejidad en trazabilidad distribuida. |
| **Lenguajes representativos** | C, Pascal, Fortran, Go (núcleo estructural). | Java, C#, Smalltalk, C++, Python (soporte OO). | Haskell, OCaml, Elixir, R (núcleo funcional), Clojure. | Prolog, Datalog, Mercury. | Erlang, Elixir, Akka (Scala/Java), Pony. |

---

#### 3.1.2. Análisis Profundo por Paradigma y Ejes Temáticos

##### A. Paradigma Imperativo / Estructural

El paradigma imperativo constituye la abstracción directa de la arquitectura Von Neumann, en la que un programa se concibe como una secuencia ordenada de órdenes que transforman el estado del sistema almacenado en memoria. Su evolución hacia la programación estructurada disciplinó el flujo de control eliminando el salto incondicional arbitrario (`goto`) en favor de tres constructos composicionales: secuencia, selección e iteración.

* **Gestión explícita del estado del sistema y secuenciación de instrucciones:** El programador es responsable directo de especificar *cómo* cambia el estado paso a paso. El orden temporal de ejecución es semánticamente vinculante: reordenar dos asignaciones dependientes altera el resultado del programa. En el nivel de análisis del compilador, esta dependencia temporal obliga a gestionar la tabla de símbolos por ámbitos (Alfonseca Moreno et al., 2006, Cap. 2), construir Grafos de Flujo de Control (CFG) y aplicar Forma de Asignación Única Estática (SSA) junto con optimizaciones de código como ejecución en tiempo de compilación, eliminación de redundancias, optimización de bucles por reducción de fuerza y eliminación de asignaciones muertas (Cap. 7, pp. 285–314).
* **Mutabilidad de memoria y efectos secundarios:** La asignación destructiva sobreescribe celdas de memoria existentes, permitiendo alta eficiencia espacial y temporal al reutilizar búferes *in-place*. Sin embargo, cuando múltiples referencias apuntan a la misma dirección (*aliasing*), una subrutina puede producir efectos secundarios (*side effects*) no evidentes en su firma. Esto limita la capacidad del compilador para reordenar instrucciones o vectorizar automáticamente sin un costoso análisis de alias (*pointer analysis*).

##### B. Paradigma Orientado a Objetos (POO)

La Programación Orientada a Objetos organiza el software como un ecosistema de entidades autónomas que combinan estado (atributos) y comportamiento (métodos) bajo una identidad definida, buscando modelar dominios complejos mediante contratos de interfaz estables.

* **Abstracción basada en datos y comportamiento combinados y modelos de encapsulamiento:** A diferencia de la separación procedimental entre estructuras de datos y funciones externas, la POO agrupa los datos junto con las operaciones autorizadas para mutarlos. El encapsulamiento oculta la representación interna mediante modificadores de acceso (`private`, `protected`, `public`), garantizando que los invariantes del objeto no sean corrompidos por código externo y desacoplando la interfaz pública de la implementación física.
* **Polimorfismo:** Permite que una misma interfaz sea satisfecha por múltiples implementaciones concretas. Como señalan Alfonseca Moreno et al. (2006, Cap. 8, Sec. 8.2.1, p. 320), en lenguajes orientados a objetos compilados como C++, el programa objeto carece en tiempo de ejecución de una tabla de símbolos completa, por lo que el enlace dinámico de métodos polimórficos exige declarar métodos virtuales e incrustar una minitabla (*vtable*) que traduce los mensajes en llamadas indirectas a funciones (introduciendo una indirección que dificulta el *inlining*). En contraste, en lenguajes interpretados o ejecutados sobre máquina virtual (como Smalltalk o Java), el entorno conserva acceso a la tabla de símbolos durante la ejecución y resuelve el despacho dinámico directamente, mientras que el polimorfismo paramétrico (genéricos o *templates*) se resuelve en compilación mediante monomorfización o borrado de tipos.
* **Herencia frente a composición:** La herencia implementa reutilización mediante relaciones jerárquicas (*es-un*), pero genera un acoplamiento estructural fuerte entre superclase y subclase: cambios en la clase base pueden invalidar supuestos de las clases derivadas (*problema de la clase base frágil*). La composición (*tiene-un*), en contraste, ensambla objetos delegando responsabilidades hacia componentes internos mediante interfaces o *traits*, favoreciendo el principio de sustitución de Liskov, el intercambio dinámico de estrategias y una menor fragilidad arquitectónica en sistemas grandes.

##### C. Paradigma Funcional

Fundamentado en el cálculo lambda ($\lambda$) de Alonzo Church, el paradigma funcional concibe la computación como la evaluación de expresiones matemáticas puras, desplazando el énfasis desde la mutación de celdas hacia la transformación declarativa de valores.

* **Inmutabilidad de datos y eliminación programática de efectos colaterales:** En un sistema funcional puro, las estructuras de datos nunca se modifican *in-place*; toda transformación produce un nuevo valor compartiendo estructuralmente las partes inalteradas (estructuras persistentes). Las operaciones con efectos externos (E/S, estado global, red) no se prohíben de facto, sino que se aíslan explícitamente en la frontera del sistema o mediante tipos algebraicos y mónadas (p. ej., `IO` en Haskell), preservando un núcleo puramente declarativo.
* **Funciones como ciudadanos de primer orden:** Las funciones pueden asignarse a variables, pasarse como argumentos, retornarse como resultados y capturar su entorno léxico mediante *clausuras* (*closures*). Como demostró Hughes (1989), las funciones de orden superior (`map`, `reduce`, `filter`) actúan como "pegamento" modular al separar la estructura de recorrido de la operación aplicada a cada elemento.
* **Transparencia referencial y evaluación perezosa (*lazy evaluation*):** Una expresión es referencialmente transparente si puede reemplazarse por su valor evaluado sin alterar el comportamiento del programa. Esta propiedad habilita el razonamiento ecuacional y permite que el compilador aplique optimizaciones algebraicas (fusión de bucles o *deforestation*). Sobre esta base, la evaluación perezosa difiere el cómputo de una expresión hasta el instante en que su valor es estrictamente requerido —implementada internamente mediante *thunks* o grafos de reducción—, permitiendo representar estructuras infinitas y desacoplar productores de consumidores, aunque exige cuidado para evitar fugas de espacio (*space leaks*) por acumulación de *thunks* no evaluados.

##### D. Paradigma Lógico / Declarativo

El paradigma lógico lleva la abstracción declarativa a su expresión más radical: el programador especifica *qué* relaciones lógicas definen una solución válida, delegando por completo en el motor de ejecución la estrategia de búsqueda para hallarla.

* **Programación basada en relaciones, unificación y resolución de cláusulas de Horn:** Tal como formalizó Kowalski (1974), la lógica de predicados puede interpretarse procedimentalmente mediante cláusulas de Horn de la forma $H \leftarrow B_1, B_2, \dots, B_n$ (donde la cabeza $H$ se satisface si todas las submetas del cuerpo $B_i$ se satisfacen). A diferencia de la asignación unidireccional imperativa, el mecanismo central es la **unificación**: una operación bidireccional de emparejamiento de patrones que busca una sustitución de términos capaz de hacer idénticas dos expresiones simbólicas. El motor combina la resolución SLD con retroceso (*backtracking*) automático para explorar ramas alternativas cuando una unificación falla.
* **Abstracción total del flujo de control por parte del programador:** En la formulación ideal $Algoritmo = L\acute{o}gica + Control$ (Kowalski, 1974), el desarrollador no escribe bucles ni bifurcaciones explícitas; el orden de evaluación y la exploración del árbol de búsqueda son responsabilidad del entorno de ejecución (p. ej., la Máquina Abstracta de Warren en Prolog). Asimismo, Alfonseca Moreno et al. (2006, Cap. 8, Sec. 8.1, pp. 318–319) explican por qué los lenguajes declarativos clásicos (como LISP o PROLOG) dependieron históricamente de intérpretes o compiladores-intérpretes: la presencia de operadores dinámicos que evalúan datos como código (`EVAL-QUOTE`), la declaración implícita con tipado dinámico (que impide al compilador fijar el tamaño estático de las variables en el programa objeto) y la delegación total de la gestión dinámica de memoria al entorno de ejecución. En la práctica industrial, además, la eficiencia en programación lógica obliga a considerar el orden de las cláusulas o emplear operadores de poda como el corte (`!`) para evitar explosiones combinatorias.

##### E. Paradigma Concurrente / Basado en Actores (Emergente)

El fin del escalado gratuito de frecuencia en procesadores mononúcleo consolidó la concurrencia como un requisito lingüístico de primer orden. Mientras el enfoque clásico de memoria compartida con hilos y cerrojos (*locks*) resulta propenso a interbloqueos (*deadlocks*) y errores sutiles de sincronización, el Modelo de Actores —formulado originalmente por Hewitt, Bishop y Steiger (1973)— propone una semántica intrínsecamente segura para sistemas concurrentes y distribuidos.

* **Modelos de paso de mensajes y aislamiento estricto de estado:** La unidad primitiva de ejecución es el *actor*, una entidad encapsulada que posee estado privado, comportamiento y un buzón (*mailbox*) de entrada. No existe memoria compartida mutable entre actores: toda comunicación ocurre mediante el envío asíncrono de mensajes inmutables. Al recibir un mensaje, un actor solo puede ejecutar tres acciones primitivas: crear nuevos actores, enviar mensajes a otros actores cuya dirección conoce y definir el comportamiento para el siguiente mensaje.
* **Mitigación de condiciones de carrera a nivel de diseño lingüístico:** Debido a que cada actor procesa los mensajes de su buzón de manera secuencial y ningún otro actor puede leer o mutar su memoria interna, las condiciones de carrera sobre estado compartido desaparecen por construcción lingüística. Ecosistemas como Erlang/OTP o Akka complementan este modelo con jerarquías de supervisión ("*let it crash*") y planificadores ligeros capaces de gestionar millones de procesos aislados. En lenguajes modernos de sistemas como Rust, esta misma filosofía se refleja en el lema *"Fearless Concurrency"*: aunque permite memoria compartida y canales de mensajes, su sistema de tipos (`Send`, `Sync`) y reglas de *ownership* garantizan en tiempo de compilación la ausencia total de *data races*.

---

#### 3.1.3. Convergencia Multiparadigma en Lenguajes Contemporáneos

Durante las últimas dos décadas, la industria del software ha desplazado los lenguajes estrictamente monoparádigmicos hacia arquitecturas **multiparadigma**. Esta convergencia responde a una necesidad pragmática del mercado: los sistemas modernos integran procesamiento intensivo de datos, interfaces orientadas a dominio, pipelines de transformación funcional y ejecución concurrente en un mismo producto, por lo que obligar a un equipo a usar un único paradigma genera fricción sintáctica y sobrecosto de integración.

Lejos de ser un agregado superficial, la adopción multiparadigma transforma la propia estructura de los lenguajes contemporáneos, tal como se observa directamente en los cuatro lenguajes objeto de la Actividad II:

1. **Python:** Aunque su modelo base es imperativo y orientado a objetos ("todo es un objeto"), incorpora profundamente herramientas funcionales —funciones de orden superior, comprensiones de listas, generadores perezosos (`yield`) y expresiones lambda— junto con *structural pattern matching* (`match`/`case`), permitiendo escribir flujos declarativos legibles sobre una base OO.
2. **R:** Diseñado alrededor de un núcleo funcional (funciones de primera clase, evaluación perezosa de argumentos y semántica de copia al modificar) combinado con operaciones vectorizadas y múltiples sistemas de objetos (S3, S4, R6), optimizando el análisis estadístico sin sacrificar extensibilidad modular.
3. **Rust:** Ejemplifica la convergencia moderna en programación de sistemas. Combina control imperativo de bajo nivel sobre memoria y *layout* físico con una fuerte influencia funcional: tipos de datos algebraicos (`enum`, `Option`, `Result`), *pattern matching* exhaustivo, inmutabilidad por defecto (`let` vs. `let mut`) e iteradores funcionales de costo cero (*zero-cost abstractions*). Además, reemplaza la herencia clásica de la POO por composición mediante *traits* y resuelve la seguridad concurrente estáticamente mediante *ownership* y *borrowing*.
4. **Mojo:** Representa la síntesis emergente para cómputo de alto rendimiento e inteligencia artificial. Adopta la ergonomía sintáctica imperativa/OO de Python, pero incorpora semántica estricta de tipos de valor, control explícito de propiedad y tiempo de vida (*ownership/lifetimes*), y metaprogramación en tiempo de compilación sobre MLIR y LLVM, eliminando la penalización de la máquina virtual interpretada.

Desde la perspectiva de la teoría de compiladores, esta convergencia impone un desafío arquitectónico significativo: diseñar una gramática libre de ambigüedades y un sistema de tipos unificado que permita combinar estas abstracciones sin degradar la legibilidad ni introducir penalizaciones ocultas en tiempo de ejecución. Tal como advierten Alfonseca Moreno et al. (2006, Cap. 8, Sec. 8.2.2–8.3, pp. 321–322), un compilador ejecuta los análisis morfológico, sintáctico y semántico una sola vez y traduce los bucles a código objeto reutilizable, mientras que un intérprete incurre en sobrecarga de análisis o despacho en cada iteración (multiplicándose en bucles intensivos de miles de ciclos); no obstante, esa penalización se mitiga cuando el lenguaje incorpora operadores primitivos altamente vectorizados respaldados por código nativo precompilado (como ocurre en R o en librerías vectoriales de Python), o cuando se adopta compilación nativa moderna sobre LLVM/MLIR como en Rust y Mojo.

---

## 4. Conclusiones

> **Nota de integración (Integrante 1):** Las conclusiones presentan la síntesis conceptual entre teoría gramatical, compilación y diseño de DSLs. Una vez integrados los resultados finales de benchmarking (Integrante 2), análisis morfosintáctico (Integrante 3) y especificación definitiva del DSL (Integrante 4), se incorporarán aquí las cifras comparativas exactas en la versión final del informe.

El análisis desarrollado a lo largo de esta investigación evidencia que la arquitectura de un lenguaje de programación establece un compromiso continuo entre **expresividad semántica**, **seguridad formal** y **eficiencia de ejecución**.

En primer término, la revisión paradigmática demuestra que las propiedades teóricas de un lenguaje condicionan directamente el trabajo del compilador y del *runtime*. Los paradigmas imperativos y orientados a objetos privilegian la cercanía al modelo de memoria de la máquina o al modelado de entidades, pero exigen análisis complejos de alias, flujo de control y despacho dinámico para optimizar el código objeto. En contraste, los paradigmas declarativos (funcional y lógico) y el modelo de actores restringen o aíslan la mutabilidad del estado, habilitando razonamiento ecuacional, paralelización segura y ausencia de condiciones de carrera por diseño, a costa de requerir infraestructuras especializadas de ejecución como evaluación diferida, optimización de cola o máquinas abstractas de inferencia. La convergencia multiparadigma contemporánea resuelve esta tensión adoptando lo mejor de cada modelo dentro de un mismo sistema de tipos.

En segundo término, la transición desde los niveles morfológico y léxico hasta el análisis sintáctico y semántico —descrita formalmente por Alfonseca Moreno et al. (2006) como la separación práctica entre lenguajes regulares (tipo 3, AFD), gramáticas independientes del contexto (tipo 2, autómata a pila) y restricciones dependientes del contexto verificadas mediante tabla de símbolos y gramáticas de atributos— confirma que las decisiones de forma nunca son meramente estéticas. El tratamiento de tokens, la distinción entre indentación significativa y delimitadores explícitos, y la rigidez del sistema de tipos determinan si el código se ejecuta mediante un bucle interpretado con penalizaciones acumulativas por iteración (como en R o CPython en bucles escalares) o si puede traducirse anticipadamente a representaciones intermedias optimizables (LLVM/MLIR en Rust y Mojo) para alcanzar rendimiento nativo sin recolector de basura.

Finalmente, el diseño de un Lenguaje de Dominio Específico (DSL) para sistemas ciberfísicos de vuelo y control autónomo de drones materializa estos principios en un entorno de ingeniería concreto: al acotar deliberadamente el alfabeto léxico, las primitivas operacionales de vuelo y las estructuras de control gramaticales, el diseñador de lenguajes restringe el espacio de programas posibles a secuencias verificables, legibles para el operador humano y seguras ante fallos críticos de energía u obstáculos.

---

## 5. Referencias Bibliográficas

Aho, A. V., Lam, M. S., Sethi, R., & Ullman, J. D. (2006). *Compilers: Principles, techniques, and tools* (2nd ed.). Addison-Wesley. [https://www.pearson.com/en-us/subject-catalog/p/compilers-principles-techniques-and-tools/P200000003344](https://www.pearson.com/en-us/subject-catalog/p/compilers-principles-techniques-and-tools/P200000003344)

Alfonseca Moreno, M., de la Cruz Echeandía, M., Ortega de la Puente, A., & Pulido Cañabate, E. (2006). *Compiladores e intérpretes: teoría y práctica*. Pearson Educación. [Texto completo en el repositorio](../compiladores-e-interpretes-teoria-y-practica.pdf)

Hewitt, C., Bishop, P., & Steiger, R. (1973). A universal modular ACTOR formalism for artificial intelligence. *Proceedings of the 3rd International Joint Conference on Artificial Intelligence (IJCAI'73)*, 235–245. [https://www.ijcai.org/Proceedings/73/Papers/027B.pdf](https://www.ijcai.org/Proceedings/73/Papers/027B.pdf)

Hughes, J. (1989). Why functional programming matters. *The Computer Journal*, *32*(2), 98–107. [https://doi.org/10.1093/comjnl/32.2.98](https://doi.org/10.1093/comjnl/32.2.98)

Kowalski, R. A. (1974). Predicate logic as programming language. *Information Processing 74: Proceedings of IFIP Congress 74*, 569–574. [https://www.doc.ic.ac.uk/~rak/papers/IFIP%2074.pdf](https://www.doc.ic.ac.uk/~rak/papers/IFIP%2074.pdf)

Modular Inc. (2025). *Mojo documentation*. [https://docs.modular.com/](https://docs.modular.com/)

Python Software Foundation. (2025). *The Python Language Reference*. [https://docs.python.org/3/reference/](https://docs.python.org/3/reference/)

R Core Team. (2025). *The R Language Definition*. R Foundation for Statistical Computing. [https://cran.r-project.org/doc/manuals/r-release/R-lang.html](https://cran.r-project.org/doc/manuals/r-release/R-lang.html)

Rust Project Developers. (2025). *The Rust Reference*. [https://doc.rust-lang.org/reference/](https://doc.rust-lang.org/reference/)

Scott, M. L. (2016). *Programming language pragmatics* (4th ed.). Morgan Kaufmann. [https://shop.elsevier.com/books/programming-language-pragmatics/scott/978-0-12-410409-9](https://shop.elsevier.com/books/programming-language-pragmatics/scott/978-0-12-410409-9)

Sebesta, R. W. (2019). *Concepts of programming languages* (12th ed.). Pearson. [https://www.pearson.com/en-us/subject-catalog/p/concepts-of-programming-languages/P200000003287](https://www.pearson.com/en-us/subject-catalog/p/concepts-of-programming-languages/P200000003287)

Van Roy, P., & Haridi, S. (2004). *Concepts, techniques, and models of computer programming*. MIT Press. [https://mitpress.mit.edu/9780262220699/concepts-techniques-and-models-of-computer-programming/](https://mitpress.mit.edu/9780262220699/concepts-techniques-and-models-of-computer-programming/)

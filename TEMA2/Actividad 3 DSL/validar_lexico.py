import re
from pathlib import Path

TOKEN_SPECS = [
    ("COMMENT_LINE", r"//[^\r\n]*"),
    ("COMMENT_BLOCK", r"/\*([^*]|\*+[^*/])*\*+/"),
    ("WS", r"[ \t\r\n]+"),
    ("NUM_DECIMAL", r"[0-9]+\.[0-9]+([eE][+-]?[0-9]+)?(m|%)?"),
    ("NUM_ENTERO", r"[0-9]+(m|%)?"),
    ("CADENA", r'"([^"\\\r\n]|\\.)*"'),
    ("OP_DOBLE", r"==|!=|<=|>=|&&|\|\|"),
    ("OP_SIMPLE", r"[+\-*/<>=!]"),
    ("DELIM", r"[(),{};]"),
    ("ID_O_PALABRA", r"[a-zA-Z_][a-zA-Z0-9_]*"),
]

KEYWORDS = {
    "mision", "si", "entonces", "sino_si", "sino", "fin_si",
    "mientras", "hacer", "fin_mientras", "verdadero", "falso",
    "armar_motores", "desarmar_motores", "despegar", "aterrizar_seguro",
    "mover_a", "ascender_relativo", "leer_altitud", "leer_bateria",
    "distancia_obstaculo", "lectura_estable", "activar_retorno_base",
    "liberar_carga", "activar_baliza", "registrar_evento",
}

master_re = re.compile("|".join(f"(?P<{name}>{pattern})" for name, pattern in TOKEN_SPECS))

for ruta in ["Programas/escenario_a_evasion.dsl", "Programas/escenario_b_entrega.dsl"]:
    texto = Path(ruta).read_text(encoding="utf-8")
    pos = 0
    tokens = []
    for m in master_re.finditer(texto):
        if m.start() != pos:
            raise SyntaxError(f"Error lexico en {ruta} cerca de: {texto[pos:pos+20]!r}")
        pos = m.end()
        kind = m.lastgroup
        lex = m.group()
        if kind in ("WS", "COMMENT_LINE", "COMMENT_BLOCK"):
            continue
        if kind == "ID_O_PALABRA":
            kind = "KEYWORD" if lex in KEYWORDS else "TK_ID"
        tokens.append((kind, lex))
    if pos != len(texto):
        raise SyntaxError(f"Caracter no reconocido al final de {ruta}")
    print(f"{ruta}: OK ({len(tokens)} tokens reconocidos)")
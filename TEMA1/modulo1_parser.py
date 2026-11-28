import re

VERBOS_VALIDOS = {
    "AGREGAR",
    "ENTREGAR",
    "CONSULTAR",
    "DEFINIR_MIN",
    "ALERTAS",
    "AYUDA",
    "SALIR",
}

RE_INSUMO = re.compile(r"^[A-Z][A-Z0-9_]*$")
RE_ENTERO_POSITIVO = re.compile(r"^[1-9][0-9]*$")


def _error(mensaje):
    return {
        "valido": False,
        "accion": None,
        "insumo": None,
        "cantidad": None,
        "error": mensaje,
    }


def _ok(accion, insumo=None, cantidad=None):
    return {
        "valido": True,
        "accion": accion,
        "insumo": insumo,
        "cantidad": cantidad,
        "error": None,
    }


def analizar_entrada(linea):
    """Sanitiza, tokeniza y valida sintácticamente una línea de comando."""
    texto = " ".join(linea.strip().split())
    if not texto:
        return _error("[Error Sintáctico]: Entrada vacía.")

    tokens = texto.upper().split(" ")
    verbo = tokens[0]

    if verbo not in VERBOS_VALIDOS:
        return _error(
            f"[Error Sintáctico]: Comando '{verbo}' desconocido. "
            "Escriba 'AYUDA' para ver los comandos válidos."
        )

    args = tokens[1:]

    if verbo in ("ALERTAS", "AYUDA", "SALIR"):
        if args:
            return _error(
                f"[Error Sintáctico]: Parámetros excesivos. Uso: {verbo}."
            )
        return _ok(verbo)

    if verbo == "CONSULTAR":
        if len(args) == 0:
            return _ok("CONSULTAR", insumo=None, cantidad=None)
        if len(args) == 1:
            insumo = args[0]
            if not RE_INSUMO.match(insumo):
                return _error(
                    f"[Error Léxico]: Identificador de insumo '{insumo}' inválido."
                )
            return _ok("CONSULTAR", insumo=insumo, cantidad=None)
        return _error(
            "[Error Sintáctico]: Parámetros excesivos. "
            "Uso: CONSULTAR o CONSULTAR <insumo>."
        )

    if verbo in ("AGREGAR", "ENTREGAR", "DEFINIR_MIN"):
        if len(args) < 2:
            etiqueta = "umbral" if verbo == "DEFINIR_MIN" else "cantidad"
            return _error(
                "[Error de Parámetros]: Parámetros insuficientes. "
                f"Sintaxis: {verbo} <insumo> <{etiqueta}>."
            )
        if len(args) > 2:
            return _error(
                "[Error Sintáctico]: Parámetros excesivos. "
                f"Uso: {verbo} <insumo> <{'umbral' if verbo == 'DEFINIR_MIN' else 'cantidad'}>."
            )

        insumo, valor_str = args[0], args[1]
        if not RE_INSUMO.match(insumo):
            return _error(
                f"[Error Léxico]: Identificador de insumo '{insumo}' inválido."
            )

        # Verificar si es entero negativo o cero antes de rechazar no-numéricos
        try:
            valor_num = int(valor_str)
            if valor_num <= 0:
                return _error(
                    "[Error de Rango]: La cantidad debe ser un número entero mayor a 0."
                )
        except ValueError:
            return _error(
                "[Error de Tipo]: La cantidad debe ser un número entero (ejemplo: 10)."
            )

        if not RE_ENTERO_POSITIVO.match(valor_str):
            return _error(
                "[Error de Rango]: La cantidad debe ser un número entero mayor a 0."
            )

        return _ok(verbo, insumo=insumo, cantidad=int(valor_str))

    return _error(f"[Error Interno]: Verbo no manejado '{verbo}'.")
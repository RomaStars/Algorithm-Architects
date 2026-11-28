def ejecutar_consultar(inventario, insumo=None):
    """Procesa CONSULTAR (global o específico). Complejidad O(1) u O(n)."""
    if insumo is None or insumo == "":
        if not inventario:
            return "El inventario está vacío. Aún no hay donaciones registradas."
        resultado = "=== BALANCE GLOBAL DEL INVENTARIO ===\n"
        for item, datos in sorted(inventario.items()):
            resultado += (
                f"  {item}: {datos['cantidad']} unidades "
                f"(Mínimo: {datos['minimo']})\n"
            )
        return resultado.rstrip()

    clave = insumo.strip().upper()
    if clave in inventario:
        cant = inventario[clave]["cantidad"]
        min_val = inventario[clave]["minimo"]
        return (
            f"[Consulta] {clave}: Hay {cant} unidades disponibles. "
            f"(Umbral mínimo: {min_val})."
        )
    return f"[Consulta] El insumo '{clave}' no se encuentra en el catálogo."


def ejecutar_definir_min(inventario, insumo, nuevo_minimo):
    """Procesa DEFINIR_MIN y aplica política de auto-registro. Complejidad O(1)."""
    clave = insumo.strip().upper()
    if clave in inventario:
        inventario[clave]["minimo"] = nuevo_minimo
        return (
            f"[Configuración] El umbral mínimo de '{clave}' se actualizó a "
            f"{nuevo_minimo} unidades."
        )
    inventario[clave] = {"cantidad": 0, "minimo": nuevo_minimo}
    return (
        f"[Configuración] Insumo '{clave}' registrado con cantidad 0 y "
        f"mínimo {nuevo_minimo}."
    )


def ejecutar_alertas(inventario):
    """Procesa ALERTAS filtrando los insumos en escasez. Complejidad O(n)."""
    alertas_activas = []
    for insumo, datos in sorted(inventario.items()):
        if datos["cantidad"] <= datos["minimo"]:
            alertas_activas.append(
                f"  [ESCASEZ] '{insumo}' tiene {datos['cantidad']} unidades "
                f"(Mínimo: {datos['minimo']})."
            )
    if alertas_activas:
        return (
            "--- REPORTE DE ALERTAS CRÍTICAS ---\n"
            + "\n".join(alertas_activas)
            + "\n-----------------------------------"
        )
    return "[OK] Todo el inventario se encuentra por encima de los niveles mínimos."


def verificar_alerta_inmediata(inventario, insumo):
    """Hook de integración: Invocado por el Módulo 2 tras una ENTREGA."""
    if insumo in inventario:
        datos = inventario[insumo]
        if datos["cantidad"] <= datos["minimo"]:
            print(
                f"\n[ALERTA AUTOMÁTICA] ¡Atención! El stock de {insumo} "
                f"ha caído a nivel crítico."
            )
            print(
                f"Stock actual: {datos['cantidad']} | "
                f"Mínimo: {datos['minimo']}\n"
            )
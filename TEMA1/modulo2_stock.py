from modulo3_consultas import verificar_alerta_inmediata


def ejecutar_agregar(inventario, insumo, cantidad):
    """Procesa AGREGAR incrementando stock o inicializando el insumo. Complejidad O(1)."""
    clave = insumo.strip().upper()
    if clave in inventario:
        inventario[clave]["cantidad"] += cantidad
        actual = inventario[clave]["cantidad"]
        minimo = inventario[clave].get("minimo", 0)
        return (
            f"[Entrada Registrada] Se agregaron {cantidad} unidades de '{clave}'. "
            f"Stock actual: {actual} (Mínimo: {minimo})."
        )

    inventario[clave] = {"cantidad": cantidad, "minimo": 0}
    return (
        f"[Nuevo Insumo] '{clave}' registrado con {cantidad} unidades "
        f"(Mínimo configurado: 0)."
    )


def ejecutar_entregar(inventario, insumo, cantidad):
    """Procesa ENTREGAR validando existencia y stock suficiente. Complejidad O(1)."""
    clave = insumo.strip().upper()
    if clave not in inventario:
        return (
            f"[Error de Operación] No se puede entregar '{clave}': "
            f"el insumo no existe en el inventario."
        )

    stock_actual = inventario[clave]["cantidad"]
    minimo = inventario[clave].get("minimo", 0)

    if cantidad > stock_actual:
        return (
            f"[Stock Insuficiente] No se pueden entregar {cantidad} unidades de '{clave}'. "
            f"Disponibles: {stock_actual}."
        )

    inventario[clave]["cantidad"] = stock_actual - cantidad
    nuevo_stock = inventario[clave]["cantidad"]

    # Hook síncrono con el Módulo 3 para alertar si el stock cae al umbral o por debajo
    verificar_alerta_inmediata(inventario, clave)

    return (
        f"[Salida Registrada] Se entregaron {cantidad} unidades de '{clave}'. "
        f"Stock restante: {nuevo_stock} (Mínimo: {minimo})."
    )


def despachar_transaccion(contrato, inventario):
    """Enruta las acciones AGREGAR y ENTREGAR desde el contrato del Módulo 1."""
    accion = contrato.get("accion")
    insumo = contrato.get("insumo")
    cantidad = contrato.get("cantidad")

    if accion == "AGREGAR":
        return ejecutar_agregar(inventario, insumo, cantidad)
    if accion == "ENTREGAR":
        return ejecutar_entregar(inventario, insumo, cantidad)

    return f"[Error Interno] Acción no soportada por el Módulo 2: '{accion}'."
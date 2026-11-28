from modulo1_parser import analizar_entrada
from modulo2_stock import despachar_transaccion
from modulo3_consultas import (
    ejecutar_alertas,
    ejecutar_consultar,
    ejecutar_definir_min,
)
from modulo4_repl import iniciar_repl


def despachar_operacion(contrato, inventario):
    """Enruta operaciones válidas hacia el Módulo 2 (stock) o el Módulo 3 (consultas/alertas)."""
    accion = contrato.get("accion")
    insumo = contrato.get("insumo")
    cantidad = contrato.get("cantidad")

    if accion in ("AGREGAR", "ENTREGAR"):
        return despachar_transaccion(contrato, inventario)
    if accion == "CONSULTAR":
        return ejecutar_consultar(inventario, insumo)
    if accion == "DEFINIR_MIN":
        return ejecutar_definir_min(inventario, insumo, cantidad)
    if accion == "ALERTAS":
        return ejecutar_alertas(inventario)

    return f"[Error Interno] Acción no soportada: '{accion}'."


if __name__ == "__main__":
    iniciar_repl(analizar_entrada, despachar_operacion)
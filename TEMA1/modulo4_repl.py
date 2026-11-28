import csv
import json
import os

RUTA_JSON = "inventario.json"
RUTA_CSV = "inventario.csv"


def cargar_inventario(ruta_json=RUTA_JSON):
    if not os.path.exists(ruta_json):
        return {}
    try:
        with open(ruta_json, mode="r", encoding="utf-8") as f:
            datos = json.load(f)
        return datos if isinstance(datos, dict) else {}
    except (json.JSONDecodeError, OSError):
        print("[Advertencia]: Archivo corrupto o ilegible. Se inicia inventario limpio.")
        return {}


def guardar_inventario(inventario, ruta_json=RUTA_JSON, ruta_csv=RUTA_CSV):
    ruta_tmp = f"{ruta_json}.tmp"
    try:
        with open(ruta_tmp, mode="w", encoding="utf-8") as f_json:
            json.dump(inventario, f_json, indent=2, ensure_ascii=False)
        os.replace(ruta_tmp, ruta_json)

        with open(ruta_csv, mode="w", encoding="utf-8", newline="") as f_csv:
            writer = csv.writer(f_csv)
            writer.writerow(["insumo", "cantidad", "minimo"])
            for insumo, reg in sorted(inventario.items()):
                writer.writerow([
                    insumo,
                    reg.get("cantidad", 0),
                    reg.get("minimo", 0),
                ])
        return True
    except OSError as e:
        print(f"[Error de Persistencia]: No se pudo guardar en disco ({e}).")
        return False


def ejecutar_comando_ayuda():
    return (
        "=== MANUAL DE COMANDOS DEL INTÉRPRETE COMUNITARIO ===\n"
        "  AGREGAR <insumo> <cantidad>   -> Registra donaciones (ej. AGREGAR arroz 25)\n"
        "  ENTREGAR <insumo> <cantidad>  -> Descuenta entregas (ej. ENTREGAR leche 10)\n"
        "  CONSULTAR [insumo]            -> Muestra stock global o de un insumo\n"
        "  DEFINIR_MIN <insumo> <umbral> -> Configura umbral crítico de alerta\n"
        "  ALERTAS                       -> Lista insumos con stock <= minimo\n"
        "  AYUDA                         -> Muestra esta guía de sintaxis\n"
        "  SALIR                         -> Guarda el inventario en disco y cierra"
    )


def ejecutar_comando_salir(inventario):
    guardar_inventario(inventario)
    total_unid = sum(item.get("cantidad", 0) for item in inventario.values())
    return (
        f"[Sesión Finalizada]: Inventario guardado "
        f"({len(inventario)} insumos, {total_unid} unidades)."
    )


def iniciar_repl(analizar_entrada, despachar_operacion):
    inventario = cargar_inventario()
    print("Intérprete de Donaciones Comunitarias activo. Escriba AYUDA o SALIR.")
    while True:
        try:
            linea = input("donaciones> ")
        except (EOFError, KeyboardInterrupt):
            print(ejecutar_comando_salir(inventario))
            break

        if not linea.strip():
            continue

        contrato = analizar_entrada(linea)  # Invoca al Módulo 1 (Lexer/Parser)
        if not contrato.get("valido", False):
            print(contrato.get("error"))
            continue

        accion = contrato.get("accion")
        if accion == "AYUDA":
            print(ejecutar_comando_ayuda())
        elif accion == "SALIR":
            print(ejecutar_comando_salir(inventario))
            break
        else:
            print(despachar_operacion(contrato, inventario))  # Módulos 2 y 3
            if accion in ("AGREGAR", "ENTREGAR", "DEFINIR_MIN"):
                guardar_inventario(inventario)
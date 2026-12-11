# benchmark de conteo y clasificacion de primos por division de prueba en python
import sys

MODULO = 1000000007
LIMITE_DEFECTO = 800000


# verifica si un entero es primo mediante division de prueba
def es_primo(n: int) -> bool:
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False

    divisor = 3
    while divisor * divisor <= n:
        if n % divisor == 0:
            return False
        divisor += 2

    return True


# asigna un peso determinista segun la clase de residuo modulo 6
def calcular_peso_primo(p: int) -> int:
    if p <= 3:
        return 1
    elif p % 6 == 1:
        return 3
    else:
        return 5


# recorre el rango completo y acumula conteo, pares gemelos y checksum
def ejecutar_benchmark(limite: int) -> tuple[int, int, int]:
    total_primos = 0
    pares_gemelos = 0
    ultimo_primo = 0
    checksum = 0

    for numero in range(2, limite + 1):
        if es_primo(numero):
            total_primos += 1
            peso = calcular_peso_primo(numero)
            bono = 0

            if ultimo_primo > 0 and (numero - ultimo_primo) == 2:
                pares_gemelos += 1
                bono = 7

            checksum = (checksum + numero * peso + bono) % MODULO
            ultimo_primo = numero

    return total_primos, pares_gemelos, checksum


# punto de entrada principal
def main() -> None:
    limite = LIMITE_DEFECTO
    if len(sys.argv) > 1:
        limite = int(sys.argv[1])

    total_primos, pares_gemelos, checksum = ejecutar_benchmark(limite)

    print(f"limite: {limite}")
    print(f"primos_encontrados: {total_primos}")
    print(f"pares_gemelos: {pares_gemelos}")
    print(f"checksum: {checksum}")


if __name__ == "__main__":
    main()

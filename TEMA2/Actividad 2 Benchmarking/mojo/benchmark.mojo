# benchmark de conteo y clasificacion de primos por division de prueba en mojo
from std.sys import argv

comptime MODULO: Int = 1000000007
comptime LIMITE_DEFECTO: Int = 800000


# verifica si un entero es primo mediante division de prueba
def es_primo(n: Int) -> Bool:
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False

    var divisor: Int = 3
    while divisor * divisor <= n:
        if n % divisor == 0:
            return False
        divisor += 2

    return True


# asigna un peso determinista segun la clase de residuo modulo 6
def calcular_peso_primo(p: Int) -> Int:
    if p <= 3:
        return 1
    elif p % 6 == 1:
        return 3
    else:
        return 5


# recorre el rango completo y acumula conteo, pares gemelos y checksum
def ejecutar_benchmark(limite: Int) -> Tuple[Int, Int, Int]:
    var total_primos: Int = 0
    var pares_gemelos: Int = 0
    var ultimo_primo: Int = 0
    var checksum: Int = 0

    for numero in range(2, limite + 1):
        if es_primo(numero):
            total_primos += 1
            var peso: Int = calcular_peso_primo(numero)
            var bono: Int = 0

            if ultimo_primo > 0 and (numero - ultimo_primo) == 2:
                pares_gemelos += 1
                bono = 7

            checksum = (checksum + numero * peso + bono) % MODULO
            ultimo_primo = numero

    return (total_primos, pares_gemelos, checksum)


# punto de entrada principal
def main() raises:
    var args = argv()
    var limite: Int = LIMITE_DEFECTO

    if len(args) > 1:
        limite = Int(args[1])

    var res = ejecutar_benchmark(limite)

    print("limite:", limite)
    print("primos_encontrados:", res[0])
    print("pares_gemelos:", res[1])
    print("checksum:", res[2])

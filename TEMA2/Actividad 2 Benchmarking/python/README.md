# Benchmark en Python

Implementación del algoritmo de conteo y clasificación de números primos por división de prueba con checksum modular en **Python 3** (CPython).

## Configuración del entorno (Linux / Ubuntu / Google Colab)

```bash
sudo apt-get update && sudo apt-get install -y python3 time
python3 --version
```

## Compilación

Python se ejecuta sobre la máquina virtual de CPython (compilación transparente a bytecode e interpretación en tiempo de ejecución), por lo que no requiere paso de compilación manual a binario nativo.

## Ejecución

Ejecución estándar (usa `N = 800000` por defecto o el límite pasado como argumento):

```bash
python3 benchmark.py 800000
```

Medición controlada de tiempo y consumo pico de memoria (Max RSS):

```bash
/usr/bin/time -v python3 benchmark.py 800000
```

## Salida esperada (`N = 800000`)

```text
limite: 800000
primos_encontrados: 63951
pares_gemelos: 6766
checksum: 907243477
```

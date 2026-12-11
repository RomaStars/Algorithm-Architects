# Benchmark en R

Implementación del algoritmo de conteo y clasificación de números primos por división de prueba con checksum modular en **R** (`Rscript`).

## Configuración del entorno (Linux / Ubuntu / Google Colab)

```bash
sudo apt-get update && sudo apt-get install -y r-base time
Rscript --version
```

## Compilación

R es un lenguaje interpretado (máquina virtual de bytecode de GNU R), por lo que no requiere compilación previa a binario nativo.

## Ejecución

Ejecución estándar (usa `N = 800000` por defecto o el límite pasado como argumento):

```bash
Rscript benchmark.R 800000
```

Medición controlada de tiempo y consumo pico de memoria (Max RSS):

```bash
/usr/bin/time -v Rscript benchmark.R 800000
```

## Salida esperada (`N = 800000`)

```text
limite: 800000
primos_encontrados: 63951
pares_gemelos: 6766
checksum: 907243477
```

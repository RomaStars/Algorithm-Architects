# Benchmark en Mojo

Implementación del algoritmo de conteo y clasificación de números primos por división de prueba con checksum modular en **Mojo** (compilado nativamente mediante MLIR + LLVM).

## Configuración del entorno (Linux / Ubuntu / Google Colab)

Instalación mediante `pip` (recomendado en Google Colab o entornos virtuales Python):

```bash
pip install mojo
mojo --version
```

Alternativa con `pixi` en entornos locales Linux/WSL2:

```bash
curl -fsSL https://pixi.sh/install.sh | bash
pixi init mojo_bench -c https://conda.modular.com/max/ -c conda-forge
cd mojo_bench && pixi add mojo
```

## Compilación a binario nativo

```bash
mojo build benchmark.mojo -o benchmark_mojo
```

## Ejecución

Ejecución estándar (usa `N = 800000` por defecto o el límite pasado como argumento):

```bash
./benchmark_mojo 800000
```

Medición controlada de tiempo y consumo pico de memoria (Max RSS):

```bash
/usr/bin/time -v ./benchmark_mojo 800000
```

## Salida esperada (`N = 800000`)

```text
limite: 800000
primos_encontrados: 63951
pares_gemelos: 6766
checksum: 907243477
```

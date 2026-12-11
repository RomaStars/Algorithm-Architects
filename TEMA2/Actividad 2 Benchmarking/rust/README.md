# Benchmark en Rust

Implementación del algoritmo de conteo y clasificación de números primos por división de prueba con checksum modular en **Rust** (compilado nativamente con LLVM).

## Configuración del entorno (Linux / Ubuntu / Google Colab)

```bash
curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh -s -- -y
source "$HOME/.cargo/env"
rustc --version
cargo --version
```

## Compilación (modo producción)

El archivo `Cargo.toml` configura optimización nivel 3 (`opt-level = 3`), LTO (`lto = true`) y `codegen-units = 1`:

```bash
cargo build --release
```

El binario nativo se genera en `./target/release/benchmark_primos`.

## Ejecución

Ejecución estándar (usa `N = 800000` por defecto o el límite pasado como argumento):

```bash
./target/release/benchmark_primos 800000
```

Medición controlada de tiempo y consumo pico de memoria (Max RSS):

```bash
/usr/bin/time -v ./target/release/benchmark_primos 800000
```

## Salida esperada (`N = 800000`)

```text
limite: 800000
primos_encontrados: 63951
pares_gemelos: 6766
checksum: 907243477
```

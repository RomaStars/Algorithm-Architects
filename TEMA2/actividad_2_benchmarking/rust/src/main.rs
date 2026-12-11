// benchmark de conteo y clasificacion de primos por division de prueba en rust
use std::env;

const MODULO: i64 = 1_000_000_007;
const LIMITE_DEFECTO: i64 = 800_000;

// verifica si un entero es primo mediante division de prueba
fn es_primo(n: i64) -> bool {
    if n < 2 {
        return false;
    }
    if n == 2 {
        return true;
    }
    if n % 2 == 0 {
        return false;
    }

    let mut divisor: i64 = 3;
    while divisor * divisor <= n {
        if n % divisor == 0 {
            return false;
        }
        divisor += 2;
    }

    true
}

// asigna un peso determinista segun la clase de residuo modulo 6
fn calcular_peso_primo(p: i64) -> i64 {
    if p <= 3 {
        1
    } else if p % 6 == 1 {
        3
    } else {
        5
    }
}

// recorre el rango completo y acumula conteo, pares gemelos y checksum
fn ejecutar_benchmark(limite: i64) -> (i64, i64, i64) {
    let mut total_primos: i64 = 0;
    let mut pares_gemelos: i64 = 0;
    let mut ultimo_primo: i64 = 0;
    let mut checksum: i64 = 0;

    for numero in 2..=limite {
        if es_primo(numero) {
            total_primos += 1;
            let peso = calcular_peso_primo(numero);
            let mut bono: i64 = 0;

            if ultimo_primo > 0 && (numero - ultimo_primo) == 2 {
                pares_gemelos += 1;
                bono = 7;
            }

            checksum = (checksum + numero * peso + bono) % MODULO;
            ultimo_primo = numero;
        }
    }

    (total_primos, pares_gemelos, checksum)
}

// punto de entrada principal
fn main() {
    let args: Vec<String> = env::args().collect();
    let mut limite: i64 = LIMITE_DEFECTO;

    if args.len() > 1 {
        limite = args[1].parse::<i64>().unwrap_or(LIMITE_DEFECTO);
    }

    let (total_primos, pares_gemelos, checksum) = ejecutar_benchmark(limite);

    println!("limite: {}", limite);
    println!("primos_encontrados: {}", total_primos);
    println!("pares_gemelos: {}", pares_gemelos);
    println!("checksum: {}", checksum);
}

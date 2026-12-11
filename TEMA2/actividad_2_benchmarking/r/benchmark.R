# benchmark de conteo y clasificacion de primos por division de prueba en r

MODULO <- 1000000007
LIMITE_DEFECTO <- 800000L

# verifica si un entero es primo mediante division de prueba
es_primo <- function(n) {
  if (n < 2L) {
    return(FALSE)
  }
  if (n == 2L) {
    return(TRUE)
  }
  if (n %% 2L == 0L) {
    return(FALSE)
  }

  divisor <- 3L
  while (divisor * divisor <= n) {
    if (n %% divisor == 0L) {
      return(FALSE)
    }
    divisor <- divisor + 2L
  }

  return(TRUE)
}

# asigna un peso determinista segun la clase de residuo modulo 6
calcular_peso_primo <- function(p) {
  if (p <= 3L) {
    return(1)
  } else if (p %% 6L == 1L) {
    return(3)
  } else {
    return(5)
  }
}

# recorre el rango completo y acumula conteo, pares gemelos y checksum
ejecutar_benchmark <- function(limite) {
  total_primos <- 0L
  pares_gemelos <- 0L
  ultimo_primo <- 0L
  checksum <- 0

  for (numero in 2L:limite) {
    if (es_primo(numero)) {
      total_primos <- total_primos + 1L
      peso <- calcular_peso_primo(numero)
      bono <- 0

      if (ultimo_primo > 0L && (numero - ultimo_primo) == 2L) {
        pares_gemelos <- pares_gemelos + 1L
        bono <- 7
      }

      checksum <- (checksum + numero * peso + bono) %% MODULO
      ultimo_primo <- numero
    }
  }

  return(list(
    total_primos = total_primos,
    pares_gemelos = pares_gemelos,
    checksum = checksum
  ))
}

# punto de entrada principal
main <- function() {
  args <- commandArgs(trailingOnly = TRUE)
  limite <- LIMITE_DEFECTO

  if (length(args) >= 1L) {
    limite <- as.integer(args[1L])
  }

  res <- ejecutar_benchmark(limite)

  cat(sprintf("limite: %d\n", limite))
  cat(sprintf("primos_encontrados: %d\n", res$total_primos))
  cat(sprintf("pares_gemelos: %d\n", res$pares_gemelos))
  cat(sprintf("checksum: %.0f\n", res$checksum))
}

main()

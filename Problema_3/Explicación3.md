# Problema3
## Descripción general

Este programa verifica si la conjetura de Collatz se cumple para todos los enteros positivos del intervalo [p,q].
Reglas de la conjetura:
Si n es par   → n = n / 2
Si n es impar → n = 3n + 1
Todos los números deben llegar a 1.
Regla obligatoria: q ≥ 100p para aplicar "demostración".

## Algoritmo general
1. **Validación de la regla:**

Verifica q ≥ 100×p.
Si no se cumple, termina con error específico.
Generación de secuencias Collatz:

Para cada n ∈ [p,q] genera secuencia completa hasta 1.
Cuenta iteraciones por número.

2. **Verificación exhaustiva:**

100% de secuencias deben terminar en 1.
Registra máximo de iteraciones.
Cálculo de estadísticas:

Número total de elementos verificados.
Máximo de iteraciones encontradas.

3. **Presentación de resultados:**

Muestra 3 ejemplos representativos: p, (p+q)//2, q.
Formato idéntico al enunciado: n=6: 6 → 3 → 10 → ... → 1.
4. **Resultado final:**

"Demostrado..." si todos los números llegan a 1.

## Ejemplo de ejecución

VERIFICADOR CONJETURA COLLATZ 
Intervalo [p,q] (ej: 6 8): 6 8
 Verificando [6, 8] (3 números)
──────────────────────────────────────────────────
 DEMOSTRADO para [6, 8]
 Máx iteraciones: 16
 Ejemplos:
  n=6: 6 → 3 → 10 → 5 → 16 → 8 → 4 → 2 → 1 → 1
  n=7: 7 → 22 → 11 → 34 → 17 → 52 → 26 → 13 → 40 → 20 → 10 → 5 → ...
  n=8: 8 → 4 → 2 → 1 → 1
Demostrado...
## Dependencias
Python 3.x instalado y agregado al PATH del sistema.
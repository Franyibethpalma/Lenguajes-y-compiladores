# Problema1
## Descripción general
Este programa analiza una cadena de expresión aritmética y clasifica cada componente en: NUMERO, OPERADOR, PAREN_IZQ, PAREN_DER, OPERANDO, ERROR. Al final verifica si los paréntesis están balanceados.
La expresión SIEMPRE se tokeniza en componentes separados por espacios o pegados.
## Algoritmo general
1. **Tokenización de la expresión**
La cadena se divide en tokens: números, operadores, paréntesis, operandos.
Se eliminan espacios extra y se usa regex para capturar correctamente.
Debe retornar TODOS los componentes válidos.
2. **Clasificación de cada token:**

NUMERO: entero o real con . (ej: 12, 3.14)
OPERADOR: + - * /
OPERANDO: letras [A-Z]+ (ej: A, VALOR, CONT)
PAREN_IZQ: (
PAREN_DER: )
ERROR: resto de casos

3. **Verificación de balanceo de paréntesis:**
Usa pila (stack): ( → PUSH, ) → POP
Final: pila vacía = PARÉNTESIS BALANCEADOS

4. **Impresión del resultado:**

Formato: TIPO valor TIPO valor ... MENSAJE_BALANCEO
Resultado final:
Se imprime cada componente clasificado + estado de paréntesis.


## Ejemplo de ejecición.

Ingrese expresión aritmética: 12+ 3 * (4)

NUMERO 12 OPERADOR + NUMERO 3 OPERADOR * PAREN_IZQ (
NUMERO 4 PAREN_DER ) 
PARÉNTESIS BALANCEADOS.

## Dependencias

Python 3.x instalado y agregado al PATH del sistema.
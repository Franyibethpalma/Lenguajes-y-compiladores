# Ejercicio 2 - Validación de Notación FEN (Forsyth–Edwards Notation)

## Descripción general
Este programa verifica si una cadena C cumple con el formato FEN, estándar para representar posiciones de ajedrez. La cadena FEN SIEMPRE contiene exactamente 6 secciones separadas por espacios.
[Tablero] [Turno] [Enroque] [Al paso] [Medio movimiento] [Movimiento total].

## Algoritmo general
1. **División de la cadena:**  
   - La cadena se divide en 6 partes: tablero, turno, enroque, al paso, medio movimiento y número de movimiento.
   Debe retornar EXACTAMENTE 6 partes,si no se muestra un error.

2. **Validación del tablero:**  
   - Se verifica que haya 8 filas separadas por `/`.  
   - Cada fila debe sumar exactamente 8 casillas (números + piezas válidas).

3. **Verificación del turno y enroques:**  
   - El turno debe ser `w` o `b`.  
   - Los enroques válidos son combinaciones de `KQkq` o `-`.

4. **Validación del campo al paso y contadores:**  
   - El campo “al paso” debe ser `-` o una columna válida (`a-h`) con fila `3` o `6`.  
   - Los dos últimos campos deben ser números.

5. **Resultado final:**  
   - Se imprime si la cadena es válida o un mensaje de error específico.

## Ejemplo de ejecución
Introduce la cadena FEN a validar:

rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1
Cadena FEN válida.
## Dependencias
- Python 3.x instalado y agregado al PATH del sistema.

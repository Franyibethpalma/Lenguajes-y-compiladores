""" Dado una cadena de expresión aritmética imprima cada componente según su clasificación
( NUMERO, OPERADOR, PAREN_IZQ, PAREN_DER, OPERANDO, ERROR).
Reglas:
NUMERO: debe ser un entero o un real con el “.”, como marcador de decimales, sin signo
OPERANDO: no debe tener espacios ni iniciar con un numero (VALOR, A, B, CONT)
OPERADOR: + - * /
Ejemplo de salida para "12+ 3 * (4)":
Salida:
NUMERO 12 OPERADOR + NUMERO 3 OPERADOR * PAREN_IZQ (
NUMERO 4 PAREN_DER ) PARÉNTESIS BALANCEADOS."""

import re
from collections import deque

def clasificar_token(token):
    """Clasifica un token como número, operador, operando o paréntesis"""
    token = token.strip()
    if re.match(r'^\d+(\.\d+)?$', token):
        return "NUMERO"
    
    # OPERADOR: + - * /
    if token in ['+', '-', '*', '/']:
        return "OPERADOR"
    
    # OPERANDO: ^[A-Z]+$ (VALOR, A, B, CONT)
    if re.match(r'^[A-Z]+$', token):
        return "OPERANDO"
    
    # Paréntesis
    if token == '(':
        return "PAREN_IZQ"
    if token == ')':
        return "PAREN_DER"
    
    return "ERROR"

def tokenizar_correcto(expresion):
    """Tokenización """
    expresion = expresion.replace(" ", "")
    patron = r'\d+\.?\d*|[+\-*/()]|[A-Z]+'
    tokens = re.findall(patron, expresion)
    return tokens

def analizar_expresion(expresion):
    """Parser"""
    tokens = tokenizar_correcto(expresion)
    componentes = []
    pila = deque()
    
    for token in tokens:
        tipo = clasificar_token(token)
        componentes.append((tipo, token))
        
        if tipo == "PAREN_IZQ":
            pila.append(token)
        elif tipo == "PAREN_DER":
            if pila:
                pila.pop()
            else:
                componentes[-1] = ("ERROR", token)
    
    balanceado = len(pila) == 0
    return componentes, balanceado

def main():
    expresion = input("Ingrese expresión aritmética: ").strip()
    
    componentes, balanceado = analizar_expresion(expresion)
    
    for tipo, valor in componentes:
        print(f"{tipo} {valor}", end=" ")
    print()
    
    print("PARÉNTESIS BALANCEADOS." if balanceado else "PARÉNTESIS NO BALANCEADOS.")

if __name__ == "__main__":
    main()
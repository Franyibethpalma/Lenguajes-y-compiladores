import re

def validar_fen(cadena):
    partes = cadena.strip().split()
    
    if len(partes) != 6:
        return False, f"Debe tener exactamente 6 secciones (tiene {len(partes)})."

    tablero, turno, enroque, al_paso, medio, mov = partes

    # Validar tablero 
    filas = tablero.split('/')
    if len(filas) != 8:
        return False, "El tablero debe tener 8 filas separadas por '/'."

    for i, fila in enumerate(filas, 1):
        conteo = 0
        for c in fila:
            if c.isdigit():
                conteo += int(c)
            elif c.isalpha():
                if c not in "prnbqkPRNBQK":
                    return False, f"Carácter inválido '{c}' en fila {i}."
                conteo += 1
            else:
                return False, f"Carácter no válido '{c}' en fila {i}."
        if conteo != 8:
            return False, f"La fila {i} '{fila}' no suma 8 casillas."

    # Validar turno
    if turno not in ("w", "b"):
        return False, f"Turno inválido: '{turno}' (debe ser 'w' o 'b')."

    # Validar enroque 
    if enroque != "-" and not re.fullmatch(r"^[KQkq-]*$", enroque):
        return False, f"Enroque inválido: '{enroque}'."

    # Validar captura al paso 
    if al_paso != "-" and not re.fullmatch(r"[a-h][36]", al_paso):
        return False, f"Captura al paso inválida: '{al_paso}'."

    # Validar contadores 
    try:
        m_juego = int(medio)
        m_total = int(mov)
        if m_juego < 0 or m_total < 0:
            return False, "Contadores no pueden ser negativos."
    except ValueError:
        return False, "Los últimos dos campos deben ser números enteros."
    
    return True, " FEN VÁLIDO"

# Casos de prueba
def pruebas_fen():
    print(" CASOS DE PRUEBA FEN\n")
    
    casos = [
        # Válido
        "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1",
        # Válido con al paso
        "rnbqkbnr/pppppppp/8/8/4P3/8/PPPP1PPP/RNBQKBNR b KQkq c3 0 1",
        # Inválido: fila incorrecta
        "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBN9 w KQkq - 0 1",
        # Inválido: turno
        "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR x KQkq - 0 1",
        # Inválido: pieza desconocida
        "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNZ w KQkq - 0 1"
    ]
    
    for i, fen in enumerate(casos, 1):
        print(f"Prueba {i}: {fen[:50]}...")
        valido, mensaje = validar_fen(fen)
        print(f"  → {mensaje}\n")

if __name__ == "__main__":
    pruebas_fen()
    
    fen = input("\nIntroduce tu cadena FEN:\n> ")
    valido, mensaje = validar_fen(fen)
    print(f"\n{mensaje}")
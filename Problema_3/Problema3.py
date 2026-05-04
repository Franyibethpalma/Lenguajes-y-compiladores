def secuencia_collatz(n):
    secuencia = [n]
    while n != 1:
        if n % 2 == 0:
            n = n // 2
        else:
            n = 3 * n + 1
        secuencia.append(n)
    return secuencia

def verificar_collatz(p, q):
    if q < 100 * p:
        print(f"Regla violada: q={q} < 100*p={100*p}")
        return False
    
    print(f"🔍 Verificando [{p}, {q}] ({q-p+1} números)")
    print("─" * 50)
    
    fallidos = 0
    max_iter = 0
    todas_secuencias = {}
    
    for n in range(p, q + 1):
        seq = secuencia_collatz(n)
        todas_secuencias[n] = seq
        
        if seq[-1] != 1:
            fallidos += 1
        
        iteraciones = len(seq) - 1
        if iteraciones > max_iter:
            max_iter = iteraciones
    
    if fallidos == 0:
        print(f" DEMOSTRADO para [{p}, {q}]")
        print(f"Máx iteraciones: {max_iter}")
        print(" Ejemplos:")
        
        ejemplos = [p, (p+q)//2, q]
        for n in ejemplos:
            seq = todas_secuencias[n]
            cadena = " → ".join(map(str, seq[:50]))
            if len(seq) > 50:
                cadena += " → ..."
            print(f"  n={n}: {cadena} → 1")
        
        print("Demostrado...")
        return True
    else:
        print(f"Fallaron {fallidos} números")
        return False

if __name__ == "__main__":
    print("=== VERIFICADOR CONJETURA COLLATZ ===")
    p, q = map(int, input("Intervalo [p,q] sin (,)(ej: 6 8): ").split())
    verificar_collatz(p, q)
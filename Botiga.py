# Constants (Substitució de Magic Numbers)
DESCOMPTE_ROBA = 0.90
RECARREC_ELECTRONICA = 1.15
DESCOMPTE_JOVE = 5
EDAT_MINIMA_ADULT = 18

def aplicar_ajustos_tipus_producte(preu_base, tipus):
    """Calcula el preu segons la categoria del producte."""
    if tipus == "ROBA":
        return preu_base * DESCOMPTE_ROBA
    elif tipus == "ELECTRONICA":
        return preu_base * RECARREC_ELECTRONICA
    return preu_base

def calcular_preu_final(preu_inicial, tipus_producte, edat_client):
    """Funció principal per calcular el cost total de la compra."""
    
    # 1. Aplicar descompte o recàrrec per tipus 
    preu_actual = aplicar_ajustos_tipus_producte(preu_inicial, tipus_producte)
    
    # 2. Aplicar xec jove si s'escau
    if edat_client < EDAT_MINIMA_ADULT:
        preu_actual -= DESCOMPTE_JOVE
        
    # 3. Validació de seguretat
    preu_final = max(0, preu_actual)
    
    return preu_final

# Execució d'exemple
if __name__ == "__main__":
    p1 = calcular_preu_final(100, "ROBA", 15)
    print(f"Total Roba (Jove): {p1}€")

    p2 = calcular_preu_final(200, "ELECTRONICA", 40)
    print(f"Total Electrònica (Adult): {p2}€")
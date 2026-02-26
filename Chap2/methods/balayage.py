def methode_balayage(f, a, b, n):
    """
    Méthode de balayage : on découpe [a,b] en n sous-intervalles
    et on cherche où f change de signe pour isoler une racine.
    f : fonction continue
    a, b : bornes de l'intervalle
    n : nombre de subdivisions
    """

    h = (b - a) / n  # pas de subdivision
    racines = []

    # On parcourt les points xi
    for i in range(n):
        x1 = a + i*h
        x2 = a + (i+1)*h

        # Si f(x1) et f(x2) ont des signes opposés, il y a une racine
        if f(x1) * f(x2) < 0:
            racines.append((x1, x2))  # intervalle contenant une racine
        
        print(f"Intervalle [{x1}, {x2}]: f(x1)={f(x1)}, f(x2)={f(x2)}")
    return racines

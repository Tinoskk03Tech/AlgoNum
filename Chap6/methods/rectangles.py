def methode_rectangles(f, a, b, n):
    """
    Méthode des rectangles (ou Riemann).
    Approximation de ∫ f(x) dx sur [a,b] en utilisant n subdivisions.
    """

    h = (b - a) / n  # largeur de chaque sous-intervalle
    s = 0

    # On utilise les points gauches (on pourrait aussi utiliser droits ou milieux)
    for i in range(n):
        xi = a + i*h
        s += f(xi)

    return h * s

def methode_trapeze(f, a, b, n):
    """
    Méthode des trapèzes.
    Approximation de ∫ f(x) dx sur [a,b] en utilisant n subdivisions.
    """

    h = (b - a) / n
    s = f(a) + f(b)

    # Somme des points intermédiaires
    for i in range(1, n):
        s += 2*f(a + i*h)

    return (h/2) * s

def methode_simpson_1_3(f, a, b, n):
    """
    Méthode de Simpson 1/3.
    Approximation de ∫ f(x) dx sur [a,b].
    n doit être pair.
    """

    if n % 2 != 0:
        raise ValueError("n doit être pair pour Simpson 1/3")

    h = (b - a) / n
    s = f(a) + f(b)

    for i in range(1, n):
        if i % 2 == 0:
            s += 2*f(a + i*h)
        else:
            s += 4*f(a + i*h)

    return (h/3) * s

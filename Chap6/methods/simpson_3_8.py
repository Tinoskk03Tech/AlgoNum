def methode_simpson_3_8(f, a, b, n):
    """
    Méthode de Simpson 3/8.
    Approximation de ∫ f(x) dx sur [a,b].
    n doit être multiple de 3.
    """

    if n % 3 != 0:
        raise ValueError("n doit être multiple de 3 pour Simpson 3/8")

    h = (b - a) / n
    s = f(a) + f(b)

    for i in range(1, n):
        if i % 3 == 0:
            s += 2*f(a + i*h)
        else:
            s += 3*f(a + i*h)

    return (3*h/8) * s

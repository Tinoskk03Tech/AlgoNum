def methode_interpolation_newton(xs, ys, x):
    """
    Interpolation polynomiale de Newton par différences divisées.
    xs : liste des abscisses
    ys : liste des ordonnées
    x  : point où l'on veut approximer f(x)
    """

    n = len(xs)
    # Construction du tableau des différences divisées
    coef = ys[:]
    for j in range(1, n):
        for i in range(n-1, j-1, -1):
            coef[i] = (coef[i] - coef[i-1]) / (xs[i] - xs[i-j])

    # Évaluation du polynôme en x
    result = coef[-1]
    for i in range(n-2, -1, -1):
        result = result * (x - xs[i]) + coef[i]

    return result


def calculer_coefficients_newton(xs, ys):
    """Calcule les coefficients de Newton (différences divisées).
    Renvoie une liste coef de même taille que xs."""

    n = len(xs)
    coef = ys[:]
    for j in range(1, n):
        for i in range(n - 1, j - 1, -1):
            coef[i] = (coef[i] - coef[i - 1]) / (xs[i] - xs[i - j])
    return coef


def convertir_newton_en_poly_standard(xs, coef):
    """Convertit un polynôme exprimé en base de Newton en coefficients
    standard (degré croissant).

    xs : liste des points d'appui
    coef : différences divisées calculées précédemment
    """

    def poly_mul(p, q):
        res = [0] * (len(p) + len(q) - 1)
        for i, a in enumerate(p):
            for j, b in enumerate(q):
                res[i + j] += a * b
        return res

    def poly_add(p, q):
        n = max(len(p), len(q))
        res = [0] * n
        for i in range(len(p)):
            res[i] += p[i]
        for i in range(len(q)):
            res[i] += q[i]
        return res

    # build polynomial by summing each Newton term
    # P(x) = \sum_{k=0}^{n-1} coef[k] * \prod_{m=0}^{k-1} (x - xs[m])
    poly = [0]
    for k in range(len(coef)):
        # compute basis polynomial for term k
        base = [1]
        for m in range(k):
            # multiply base by (x - xs[m])
            new = [0] * (len(base) + 1)
            for i, a in enumerate(base):
                new[i] += a * (-xs[m])
                new[i + 1] += a
            base = new
        # scale by coefficient
        base = [c * coef[k] for c in base]
        # add to total poly
        if len(base) > len(poly):
            poly += [0] * (len(base) - len(poly))
        for i, c in enumerate(base):
            poly[i] += c
    return poly

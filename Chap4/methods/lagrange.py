def methode_lagrange(xs, ys, x):
    """
    Interpolation polynomiale de Lagrange.
    xs : liste des abscisses
    ys : liste des ordonnées correspondantes
    x  : point où l'on veut approximer f(x)
    """

    n = len(xs)
    result = 0

    # On construit le polynôme de Lagrange
    for i in range(n):
        # Calcul du polynôme de base L_i(x)
        Li = 1
        for j in range(n):
            if j != i:
                Li *= (x - xs[j]) / (xs[i] - xs[j])
        # Ajout de la contribution de ce terme
        result += ys[i] * Li

    return result


def coeffs_lagrange(xs, ys):
    """Retourne les coefficients (degré 0 à n-1) du polynôme de Lagrange.
    Les coefficients sont renvoyés sous forme de floats (peuvent être convertis
    en fractions pour un affichage exact)."""

    # utilitaires de polynome
    def poly_mul(p, q):
        res = [0] * (len(p) + len(q) - 1)
        for i, a in enumerate(p):
            for j, b in enumerate(q):
                res[i + j] += a * b
        return res

    def poly_add(p, q):
        # additionne deux polynômes représentés par listes
        n = max(len(p), len(q))
        res = [0] * n
        for i in range(len(p)):
            res[i] += p[i]
        for i in range(len(q)):
            res[i] += q[i]
        return res

    n = len(xs)
    poly = [0]
    for i in range(n):
        # calculer Li(x) = produit_{j!=i} (x - xs[j]) / (xs[i]-xs[j])
        Li = [1]
        denom = 1
        for j in range(n):
            if j == i:
                continue
            # multiplier par (x - xs[j])
            Li = poly_mul(Li, [-xs[j], 1])
            denom *= (xs[i] - xs[j])
        Li = [c / denom for c in Li]
        # ajouter ys[i] * Li à polynome total
        Li = [c * ys[i] for c in Li]
        poly = poly_add(poly, Li)
    return poly

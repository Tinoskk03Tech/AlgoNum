def methode_moindres_carres(xs, ys):
    """
    Approximation linéaire au sens des moindres carrés.
    On cherche la droite y = a*x + b qui minimise l'erreur.
    """

    n = len(xs)
    # Calcul des sommes nécessaires
    Sx = sum(xs)
    Sy = sum(ys)
    Sxx = sum(x*x for x in xs)
    Sxy = sum(xs[i]*ys[i] for i in range(n))

    # Formules des moindres carrés
    a = (n*Sxy - Sx*Sy) / (n*Sxx - Sx*Sx)
    b = (Sy - a*Sx) / n

    return a, b

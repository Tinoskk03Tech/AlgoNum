def methode_point_milieu(f, x0, y0, h, n):
    """
    Méthode du point milieu (ordre 2).
    """

    xs, ys = [x0], [y0]

    for _ in range(n):
        # calcul de la pente au milieu
        k1 = f(x0, y0)
        k2 = f(x0 + h/2, y0 + h/2 * k1)

        # mise à jour
        y0 = y0 + h * k2
        x0 = x0 + h

        xs.append(x0)
        ys.append(y0)

    return xs, ys

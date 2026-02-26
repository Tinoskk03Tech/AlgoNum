def methode_heun(f, x0, y0, h, n):
    """
    Méthode de Heun (ordre 2, aussi appelée Euler amélioré). Runge Kutta d'ordre 2.
    """

    xs, ys = [x0], [y0]

    for _ in range(n):
        # prédiction avec Euler
        y_pred = y0 + h * f(x0, y0)

        # correction avec la moyenne des pentes
        y0 = y0 + (h/2) * (f(x0, y0) + f(x0 + h, y_pred))
        x0 = x0 + h

        xs.append(x0)
        ys.append(y0)

    return xs, ys

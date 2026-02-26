def methode_rk4(f, x0, y0, h, n):
    """
    Méthode de Runge-Kutta d'ordre 4 (RK4).
    """

    xs, ys = [x0], [y0]

    for _ in range(n):
        # calcul des 4 pentes
        k1 = h * f(x0, y0)
        k2 = h * f(x0 + h/2, y0 + k1/2)
        k3 = h * f(x0 + h/2, y0 + k2/2)
        k4 = h * f(x0 + h, y0 + k3)

        # combinaison pondérée
        y0 = y0 + (k1 + 2*k2 + 2*k3 + k4) / 6
        x0 = x0 + h

        xs.append(x0)
        ys.append(y0)

    return xs, ys

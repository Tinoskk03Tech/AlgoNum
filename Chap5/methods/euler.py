def methode_euler(f, x0, y0, h, n):
    """
    Méthode d'Euler (ordre 1).
    f : fonction dérivée y' = f(x,y)
    x0 : valeur initiale de x
    y0 : valeur initiale de y
    h : pas de discrétisation
    n : nombre d'itérations
    """

    xs, ys = [x0], [y0]  # listes pour stocker les points

    for _ in range(n):
        # Formule d'Euler : y_{n+1} = y_n + h*f(x_n, y_n)
        y0 = y0 + h * f(x0, y0)
        x0 = x0 + h

        xs.append(x0)
        ys.append(y0)

    return xs, ys

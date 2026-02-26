def methode_secante(f, x0, x1, tol=1e-6, max_iter=100):
    """
    Méthode de la sécante : approximation de la dérivée par deux points.
    """

    for _ in range(max_iter):
        if f(x1) - f(x0) == 0:
            raise ZeroDivisionError("Division par zéro")
        x2 = x1 - f(x1)*(x1 - x0)/(f(x1) - f(x0))
        if abs(x2 - x1) < tol:
            return x2
        x0, x1 = x1, x2
        print(f"Iteration {_+1}: x0={x0}, x1={x1}, f(x1)={f(x1)}")
    return x1

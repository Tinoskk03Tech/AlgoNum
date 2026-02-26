def methode_newton_raphson(f, df, x0, tol=1e-6, max_iter=100):
    """
    Méthode de Newton-Raphson : utilise la dérivée pour converger rapidement.
    """

    x = x0
    for _ in range(max_iter):
        if df(x) == 0:
            raise ZeroDivisionError("Dérivée nulle")
        x_new = x - f(x)/df(x)
        if abs(x_new - x) < tol:
            return x_new
        x = x_new
        print(f"Iteration {_+1}: x={x}, f(x)={f(x)}, df(x)={df(x)}")
    return x

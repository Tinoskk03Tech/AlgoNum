def methode_dichotomie(f, a, b, tol=1e-6, max_iter=100):
    """
    Méthode de dichotomie : on réduit l'intervalle en deux à chaque étape.
    """

    if f(a) * f(b) > 0:
        raise ValueError("Pas de racine dans l'intervalle donné")

    for _ in range(max_iter):
        m = (a + b) / 2  # milieu
        if abs(f(m)) < tol or (b - a)/2 < tol:
            return m
        if f(a) * f(m) < 0:
            b = m
        else:
            a = m
        print(f"Iteration {_+1}: a={a}, b={b}, m={m}, f(m)={f(m)}")
    return (a + b) / 2

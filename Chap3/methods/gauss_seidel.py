def methode_gauss_seidel(A, b, tol=1e-6, max_iter=100):
    """
    Méthode de Gauss-Seidel : utilise immédiatement les nouvelles valeurs
    calculées dans la même itération.
    """

    n = len(A)
    x = [0]*n

    for _ in range(max_iter):
        x_new = x[:]
        for i in range(n):
            # somme avec les nouvelles valeurs déjà calculées
            somme1 = sum(A[i][j]*x_new[j] for j in range(i))
            # somme avec les anciennes valeurs restantes
            somme2 = sum(A[i][j]*x[j] for j in range(i+1, n))
            # mise à jour de xi
            x_new[i] = (b[i] - somme1 - somme2) / A[i][i]

        if max(abs(x_new[i]-x[i]) for i in range(n)) < tol:
            return x_new

        x = x_new

        print(f"Iteration {_+1}: x={x}, Ax={ [sum(A[i][j]*x[j] for j in range(n)) for i in range(n)] }, b={b}")

    return x

def methode_jacobi(A, b, tol=1e-6, max_iter=100):
    """
    Méthode de Jacobi : chaque nouvelle valeur est calculée uniquement
    avec les anciennes valeurs de l'itération précédente.
    """

    n = len(A)            # nombre d'équations
    x = [0]*n             # solution initiale (vecteur nul)

    for _ in range(max_iter):
        # Calcul des nouvelles valeurs
        x_new = []
        for i in range(n):
            # somme des termes hors diagonale
            somme = sum(A[i][j]*x[j] for j in range(n) if j != i)
            # nouvelle valeur de xi
            x_new.append((b[i] - somme) / A[i][i])

        # Critère d'arrêt : si la différence est petite
        if max(abs(x_new[i]-x[i]) for i in range(n)) < tol:
            return x_new

        x = x_new

        print(f"Iteration {_+1}: x={x}, Ax={ [sum(A[i][j]*x[j] for j in range(n)) for i in range(n)] }, b={b}")             

    return x

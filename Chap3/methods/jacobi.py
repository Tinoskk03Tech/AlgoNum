def methode_jacobi(A, b, tol=1e-6, max_iter=50):
    """
    Méthode de Jacobi : chaque nouvelle valeur est calculée uniquement
    avec les anciennes valeurs de l'itération précédente.
    Convergence garantie seulement si la matrice est diagonalement dominante.
    """

    n = len(A)
    x = [0.0] * n
    divergence_limit = 1e15

    for iteration in range(max_iter):
        x_new = []
        for i in range(n):
            somme = sum(A[i][j] * x[j] for j in range(n) if j != i)
            x_new.append((b[i] - somme) / A[i][i])

        # Affichage de l'itération
        Ax = [sum(A[i][j] * x_new[j] for j in range(n)) for i in range(n)]
        print(f"Iteration {iteration+1}: x={x_new}, Ax={Ax}, b={b}")

        # Détection de divergence
        norm = max(abs(val) for val in x_new) if x_new else 0
        if norm > divergence_limit:
            print(f"  [Avertissement] Jacobi diverge (norme={norm:.2e} > {divergence_limit:.2e})")
            break

        # Critère d'arrêt : convergence
        diff = max(abs(x_new[i] - x[i]) for i in range(n)) if x else float('inf')
        if diff < tol:
            return x_new

        x = x_new

    return x

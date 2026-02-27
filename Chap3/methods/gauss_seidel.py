def methode_gauss_seidel(A, b, tol=1e-6, max_iter=50):
    """
    Méthode de Gauss-Seidel : utilise immédiatement les nouvelles valeurs
    calculées dans la même itération.
    Convergence garantie seulement si la matrice est diagonalement dominante.
    """

    n = len(A)
    x = [0.0] * n
    divergence_limit = 1e15

    for iteration in range(max_iter):
        x_old = x[:]
        for i in range(n):
            # somme avec les nouvelles valeurs déjà calculées
            somme1 = sum(A[i][j] * x[j] for j in range(i))
            # somme avec les anciennes valeurs restantes
            somme2 = sum(A[i][j] * x[j] for j in range(i+1, n))
            # mise à jour de xi
            x[i] = (b[i] - somme1 - somme2) / A[i][i]

        # Affichage de l'itération
        Ax = [sum(A[i][j] * x[j] for j in range(n)) for i in range(n)]
        print(f"Iteration {iteration+1}: x={x}, Ax={Ax}, b={b}")

        # Détection de divergence
        norm = max(abs(val) for val in x) if x else 0
        if norm > divergence_limit:
            print(f"  [Avertissement] Gauss-Seidel diverge (norme={norm:.2e} > {divergence_limit:.2e})")
            break

        # Critère d'arrêt : convergence
        diff = max(abs(x[i] - x_old[i]) for i in range(n)) if x_old else float('inf')
        if diff < tol:
            return x

    return x

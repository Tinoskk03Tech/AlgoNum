def methode_gauss_pivot_partiel(A, b):
    """
    Méthode de Gauss avec pivot partiel :
    on choisit le plus grand pivot en valeur absolue dans la colonne.
    """

    n = len(A)

    for k in range(n-1):
        # Recherche du pivot maximal dans la colonne k
        max_row = max(range(k, n), key=lambda i: abs(A[i][k]))
        if max_row != k:
            A[k], A[max_row] = A[max_row], A[k]
            b[k], b[max_row] = b[max_row], b[k]

        for i in range(k+1, n):
            factor = A[i][k] / A[k][k]
            for j in range(k, n):
                A[i][j] -= factor * A[k][j]
            b[i] -= factor * b[k]

    # Résolution par substitution arrière
    x = [0]*n
    for i in range(n-1, -1, -1):
        x[i] = (b[i] - sum(A[i][j]*x[j] for j in range(i+1, n))) / A[i][i]

    print(f"Solution finale: x={x}, Ax={ [sum(A[i][j]*x[j] for j in range(n)) for i in range(n)] }, b={b}")

    return x

def methode_gauss_pivot_total(A, b):
    """
    Méthode de Gauss avec pivot total :
    on choisit le plus grand pivot en valeur absolue dans toute la sous-matrice.
    """

    n = len(A)
    perm = list(range(n))  # permutation des colonnes

    for k in range(n-1):
        # Recherche du pivot maximal dans la sous-matrice
        i_max, j_max = max(((i, j) for i in range(k, n) for j in range(k, n)),
                           key=lambda ij: abs(A[ij[0]][ij[1]]))

        # Permutation des lignes
        if i_max != k:
            A[k], A[i_max] = A[i_max], A[k]
            b[k], b[i_max] = b[i_max], b[k]

        # Permutation des colonnes
        if j_max != k:
            for row in A:
                row[k], row[j_max] = row[j_max], row[k]
            perm[k], perm[j_max] = perm[j_max], perm[k]

        # Élimination
        for i in range(k+1, n):
            factor = A[i][k] / A[k][k]
            for j in range(k, n):
                A[i][j] -= factor * A[k][j]
            b[i] -= factor * b[k]

    # Résolution par substitution arrière
    x = [0]*n
    for i in range(n-1, -1, -1):
        x[i] = (b[i] - sum(A[i][j]*x[j] for j in range(i+1, n))) / A[i][i]

    # Réarrangement des solutions selon permutation
    x_final = [0]*n
    for i in range(n):
        x_final[perm[i]] = x[i]

    return x_final

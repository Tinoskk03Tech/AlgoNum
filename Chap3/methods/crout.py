def methode_crout(A):
    """
    Décomposition LU selon Crout : A = L * U
    L : matrice triangulaire inférieure avec diagonale libre
    U : matrice triangulaire supérieure avec diagonale = 1
    """

    n = len(A)
    L = [[0]*n for _ in range(n)]
    U = [[0]*n for _ in range(n)]

    for i in range(n):
        U[i][i] = 1  # diagonale de U fixée à 1

    for j in range(n):
        for i in range(j, n):
            L[i][j] = A[i][j] - sum(L[i][k] * U[k][j] for k in range(j))
        for i in range(j + 1, n):
            # Dans Crout, on remplit U[j][i] (colonne i de la ligne j)
            U[j][i] = (A[j][i] - sum(L[j][k] * U[k][i] for k in range(j))) / L[j][j]

    return L, U

def methode_doolittle(A):
    """
    Décomposition LU selon Doolittle : A = L * U
    L : matrice triangulaire inférieure avec diagonale = 1
    U : matrice triangulaire supérieure
    """

    n = len(A)
    L = [[0]*n for _ in range(n)]
    U = [[0]*n for _ in range(n)]

    for i in range(n):
        L[i][i] = 1  # diagonale de L fixée à 1

    for j in range(n):
        for i in range(j+1):
            U[i][j] = A[i][j] - sum(L[i][k]*U[k][j] for k in range(i))
        for i in range(j, n):
            L[i][j] = (A[i][j] - sum(L[i][k]*U[k][j] for k in range(j))) / U[j][j]

    return L, U

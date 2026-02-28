"""
Fonctions utilitaires pour la résolution des systèmes linéaires
Implémentation en pur Python (sans dépendance numpy) pour garantir
interopérabilité avec les représentations list-of-lists utilisées
dans les méthodes (Crout / Doolittle / Cholesky).
"""

def remontee(U, y):
    """Résout U x = y avec U triangulaire supérieure.
    U: liste de listes, y: liste
    Retourne x comme liste de floats.
    """
    n = len(y)
    x = [0.0] * n
    for i in range(n - 1, -1, -1):
        s = 0.0
        for j in range(i + 1, n):
            s += U[i][j] * x[j]
        x[i] = (y[i] - s) / U[i][i]
    return x


def descente(L, b):
    """Résout L y = b avec L triangulaire inférieure.
    L: liste de listes, b: liste
    Retourne y comme liste de floats.
    """
    n = len(b)
    y = [0.0] * n
    for i in range(n):
        s = 0.0
        for j in range(i):
            s += L[i][j] * y[j]
        y[i] = (b[i] - s) / L[i][i]
    return y


def solve_lu(A, b, decomposition_func):
    """Décompose A via `decomposition_func(A)` qui retourne (L, U)
    puis résout AX = b en deux étapes (descente puis remontée).
    Retourne la solution X comme liste de floats.
    """
    L, U = decomposition_func(A)
    y = descente(L, b)
    x = remontee(U, y)
    return x


def solve_cholesky(A, b, decomposition_func):
    """Résout AX = b en utilisant la décomposition Cholesky A = L * L^T.
    decomposition_func(A) retourne L (triangulaire inférieure).
    Étapes:
    1. Résout Ly = b (descente)
    2. Résout L^T x = y (remontée avec matrice transposée)
    Retourne la solution X comme liste de floats.

    Lève ValueError si la décomposition échoue (matrice non SPD).
    """
    try:
        L = decomposition_func(A)
        y = descente(L, b)
        # Résout L^T x = y : transpose de L
        n = len(L)
        LT = [[L[j][i] for j in range(n)] for i in range(n)]
        x = remontee(LT, y)
        return x
    except ValueError as e:
        # Si la matrice n'est pas symétrique définie positive
        raise ValueError(f"Cholesky impossible : {e}")


def is_symmetric(A, tol=0):
    """Retourne True si A est symétrique (A[i][j] == A[j][i])."""
    n = len(A)
    for i in range(n):
        for j in range(i + 1, n):
            if abs(A[i][j] - A[j][i]) > tol:
                return False
    return True


def is_diagonally_dominant(A):
    """Vérifie si la matrice est strictement diagonalement dominante par lignes."""
    n = len(A)
    for i in range(n):
        diag = abs(A[i][i])
        off = sum(abs(A[i][j]) for j in range(n) if j != i)
        if diag < off:
            return False
    return True

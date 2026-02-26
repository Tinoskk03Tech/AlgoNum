import math
from fractions import Fraction

def methode_cholesky(A):
    """
    Décomposition de Cholesky : A = L * L^T
    Affiche L et L^T en fractions.
    """
    n = len(A)
    L = [[Fraction(0,1) for _ in range(n)] for _ in range(n)]

    for i in range(n):
        for j in range(i+1):
            somme = sum(L[i][k]*L[j][k] for k in range(j))
            if i == j:
                # élément diagonal
                val = A[i][i] - somme
                # Convertir en float pour la racine carrée
                val_float = float(val)
                racine_float = math.sqrt(val_float)
                # Si c'est proche d'un entier, garder la fraction exacte
                racine_int = round(racine_float)
                if abs(racine_int * racine_int - val_float) < 1e-10:
                    L[i][j] = Fraction(racine_int, 1)
                else:
                    L[i][j] = Fraction(racine_float).limit_denominator()
            else:
                L[i][j] = Fraction(A[i][j] - somme, 1) / L[j][j]

    return L

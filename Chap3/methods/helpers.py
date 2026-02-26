"""
Fonctions utilitaires pour la résolution des systèmes linéaires
"""

import numpy as np


def remontee(U, y):
    """
    Résout un système triangulaire supérieur UX = y par la méthode de remontée.
    (Formule page 12)
    """
    n = len(y)
    x = np.zeros(n)
    for i in range(n - 1, -1, -1):
        somme = np.dot(U[i, i + 1:], x[i + 1:])
        x[i] = (y[i] - somme) / U[i, i]
    return x


def descente(L, b):
    """
    Résout un système triangulaire inférieur Ly = b par la méthode de descente.
    """
    n = len(b)
    y = np.zeros(n)
    for i in range(n):
        somme = np.dot(L[i, :i], y[:i])
        # La diagonale de L peut contenir des 1 (Doolittle) ou non (Crout)
        y[i] = (b[i] - somme) / L[i, i]
    return y


def solve_lu(A, b, decomposition_func):
    """
    Résout AX = b en utilisant la décomposition LU spécifiée.
    1. Décompose A = LU
    2. Résout Ly = b par descente
    3. Résout Ux = y par remontée
    """
    L, U = decomposition_func(A)
    y = descente(L, b)
    x = remontee(U, y)
    return x

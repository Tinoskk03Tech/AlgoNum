def methode_gauss_jordan(A, b):
    """Résout AX = b par méthode de Gauss-Jordan (réduction en forme échelonnée réduite).
    A: liste de listes (n x n), b: liste (n)
    Retourne la solution x comme liste de floats.
    """
    # Construire la matrice augmentée (copie pour ne pas modifier les entrées)
    n = len(A)
    M = [ [float(A[i][j]) for j in range(n)] + [float(b[i])] for i in range(n) ]

    row = 0
    for col in range(n):
        # Trouver pivot avec valeur maximale en valeur absolue
        sel = max(range(row, n), key=lambda r: abs(M[r][col]))
        if abs(M[sel][col]) < 1e-12:
            continue
        # Swap
        M[row], M[sel] = M[sel], M[row]
        # Normalize pivot row
        pivot = M[row][col]
        M[row] = [val / pivot for val in M[row]]
        # Eliminer autres lignes
        for r in range(n):
            if r == row:
                continue
            factor = M[r][col]
            if factor == 0:
                continue
            M[r] = [M[r][c] - factor * M[row][c] for c in range(n + 1)]
        row += 1
        if row == n:
            break

    # Extraire solution
    x = [0.0] * n
    for i in range(n):
        x[i] = M[i][n]
    return x

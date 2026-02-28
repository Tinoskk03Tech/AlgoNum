from methods.jacobi import methode_jacobi
from methods.gauss_seidel import methode_gauss_seidel
from methods.cholesky import methode_cholesky
from methods.crout import methode_crout
from methods.doolittle import methode_doolittle
from methods.gauss_pivot_partiel import methode_gauss_pivot_partiel
from methods.gauss_pivot_total import methode_gauss_pivot_total
from methods.gauss_jordan import methode_gauss_jordan
from methods.helpers import solve_lu, solve_cholesky

from fractions import Fraction


def to_fraction(val):
    try:
        return Fraction(val).limit_denominator()
    except Exception:
        return val


def format_fraction_readable(frac):
    """Format as decimal number."""
    if isinstance(frac, Fraction):
        return f"{float(frac):.6f}"
    try:
        return f"{float(frac):.6f}"
    except:
        return str(frac)


def format_vector(v):
    "Convert vector to readable fractions"
    formatted = [to_fraction(x) for x in v]
    return "[" + ", ".join(format_fraction_readable(x) for x in formatted) + "]"


def format_matrix(M):
    "Convert matrix to readable fractions"
    formatted = [[to_fraction(entry) for entry in row] for row in M]
    rows = []
    for row in formatted:
        row_str = "[" + ", ".join(format_fraction_readable(x) for x in row) + "]"
        rows.append(row_str)
    return "\n".join(rows)


def input_dimension(default_n=3):
    """Ask for matrix size n (number of rows/columns)."""
    try:
        n = int(input(f"Dimension n de la matrice (défaut {default_n}): ") or default_n)
        if n <= 0:
            raise ValueError
        return n
    except ValueError:
        print("Dimension invalide, j'utilise le défaut.")
        return default_n


def input_matrix_once(n, default=None):
    """Read n rows from the user, space/comma separated numbers.

    If the user just presses Enter on the first prompt, return default.
    """
    if default is None:
        default = []
    first = input(f"Entrez les coefficients de la matrice ligne par ligne (vide pour défaut)\n>>> ")
    if not first.strip():
        return default
    # parse first line then read remaining n-1 lines
    def parse_row(line):
        s = line.replace(',', ' ')
        return [float(x) for x in s.split()]
    try:
        row0 = parse_row(first)
        if len(row0) != n:
            raise ValueError(f"attendu {n} valeurs, obtenu {len(row0)}")
        M = [row0]
        for i in range(1, n):
            line = input(f"ligne {i+1} : ")
            r = parse_row(line)
            if len(r) != n:
                raise ValueError(f"attendu {n} valeurs, obtenu {len(r)}")
            M.append(r)
        return M
    except Exception as e:
        print("Erreur de saisie :", e)
        return input_matrix_once(n, default)


def input_vector_once(n, default=None):
    """Read a vector of length n with space-separated values.

    Single prompt; empty -> default.
    """
    if default is None:
        default = []
    s = input(f"Vecteur b (n={n}, valeurs séparées par espaces, vide pour défaut): ")
    if not s.strip():
        return default
    try:
        parts = s.replace(',', ' ').split()
        v = [float(x) for x in parts]
        if len(v) != n:
            raise ValueError(f"attendu {n} valeurs, obtenu {len(v)}")
        return v
    except Exception as e:
        print("Erreur de saisie :", e)
        return input_vector_once(n, default)


if __name__ == "__main__":
    print("\n\t=== Chapitre 3 : Systèmes linéaires ===")

    matrice_test = {
        "symétrique_définie_positive": [[4, 1, 0], [1, 5, 1], [0, 1, 3]],
        "diagonalement_dominante": [[10, 1, 2], [2, 8, 1], [1, 1, 5]],
        "générale": [[1, 3, 3], [2, 2, 5], [3, 2, 6]]
    }
    b_default = [-2, 7, 12]

    # prepare matrix and vector once
    n = input_dimension()
    A = input_matrix_once(n, matrice_test["symétrique_définie_positive"])
    b = input_vector_once(n, b_default)

    # convert to Fraction for exact arithmetic (algorithms expect rationals)
    A = [[Fraction(entry) for entry in row] for row in A]
    b = [Fraction(val) for val in b]

    # structural checks
    from methods.helpers import is_symmetric, is_diagonally_dominant
    symmetric = is_symmetric(A)
    diagonally_dom = is_diagonally_dominant(A)
    print("\n[Aide] Cholesky nécessite une matrice symétrique définie positive.")
    if not symmetric:
        print("    * matrice actuellement NON symétrique")
    if not diagonally_dom:
        print("    * matrice pas diagonalement dominante => itératives peuvent diverger")
    if symmetric and diagonally_dom:
        print("    * entrée semble convenir à toutes les méthodes")

    while True:
        print("\n\nChoisissez une méthode :")
        print("1 - Jacobi")
        print("2 - Gauss-Seidel")
        print("3 - Cholesky")
        print("4 - Crout")
        print("5 - Doolittle")
        print("6 - Gauss pivot partiel")
        print("7 - Gauss pivot total")
        print("8 - Gauss-Jordan (réduction)")
        print("0 - Quitter")

        choix = input("Votre choix : ")

        if choix == "0":
            print("\nAu revoir!")
            break

        if choix == "1":
            if not diagonally_dom:
                resp = input("Jacobi risque de diverger, continuer ? (o/n) ")
                if resp.lower() != 'o':

                    continue
            sol = methode_jacobi(A, b)
            print("Jacobi:", format_vector(sol))
        elif choix == "2":
            if not diagonally_dom:
                resp = input("Gauss-Seidel risque de diverger, continuer ? (o/n) ")
                if resp.lower() != 'o':
                    continue
            sol = methode_gauss_seidel(A, b)
            print("Gauss-Seidel:", format_vector(sol))
        elif choix == "3":
            if not symmetric:
                print("Cholesky impossible : matrice non symétrique")
                continue
            try:
                L = methode_cholesky(A)
                print("Cholesky L:")
                print(format_matrix(L))
                sol = solve_cholesky(A, b, methode_cholesky)
                print("Solution (Cholesky):", format_vector(sol))
            except ValueError as e:
                print(f"Cholesky: {e}")
        elif choix == "4":
            L, U = methode_crout(A)
            print("Crout L:")
            print(format_matrix(L))
            print("Crout U:")
            print(format_matrix(U))
            sol = solve_lu(A, b, methode_crout)
            print("Solution (Crout):", format_vector(sol))
        elif choix == "5":
            L, U = methode_doolittle(A)
            print("Doolittle L:")
            print(format_matrix(L))
            print("Doolittle U:")
            print(format_matrix(U))
            sol = solve_lu(A, b, methode_doolittle)
            print("Solution (Doolittle):", format_vector(sol))
        elif choix == "6":
            sol = methode_gauss_pivot_partiel([row[:] for row in A], b[:])
            print("Gauss pivot partiel:", format_vector(sol))
        elif choix == "7":
            sol = methode_gauss_pivot_total([row[:] for row in A], b[:])
            print("Gauss pivot total:", format_vector(sol))
        elif choix == "8":
            sol = methode_gauss_jordan([row[:] for row in A], b[:])
            print("Gauss-Jordan:", format_vector(sol))
        else:
            print("Choix invalide.")

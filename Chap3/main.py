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
    """Format a Fraction object as a readable string."""
    if isinstance(frac, Fraction):
        if frac.denominator == 1:
            return str(frac.numerator)
        else:
            return f"{frac.numerator}/{frac.denominator}"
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

if __name__ == "__main__":
    print("\n\t=== Chapitre 3 : Systèmes linéaires ===")

    matrice_test = {
        "symétrique_définie_positive": [[4, 1, 0], [1, 5, 1], [0, 1, 3]],
        "diagonalement_dominante": [[10, 1, 2], [2, 8, 1], [1, 1, 5]],
        "générale": [[1, 3, 3], [2, 2, 5], [3, 2, 6]]
    }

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

        A = [[4, 1, 0], [1, 5, 1], [0, 1, 3]]
        b = [-2,7,12]

        if choix == "1":
            sol = methode_jacobi(A, b)
            print("Jacobi:", format_vector(sol))
        elif choix == "2":
            sol = methode_gauss_seidel(A, b)
            print("Gauss-Seidel:", format_vector(sol))
        elif choix == "3":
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
        elif choix == "0":
            print("\nAu revoir!")
            break
        else:
            print("Choix invalide.")

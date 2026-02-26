from methods.jacobi import methode_jacobi
from methods.gauss_seidel import methode_gauss_seidel
from methods.cholesky import methode_cholesky
from methods.crout import methode_crout
from methods.doolittle import methode_doolittle
from methods.gauss_pivot_partiel import methode_gauss_pivot_partiel
from methods.gauss_pivot_total import methode_gauss_pivot_total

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

    while True:
        print("\n\nChoisissez une méthode :")
        print("1 - Jacobi")
        print("2 - Gauss-Seidel")
        print("3 - Cholesky")
        print("4 - Crout")
        print("5 - Doolittle")
        print("6 - Gauss pivot partiel")
        print("7 - Gauss pivot total")
        print("0 - Quitter")

        choix = input("Votre choix : ")

        A = [[4,1],[2,5]]
        b = [1,2]

        if choix == "1":
            sol = methode_jacobi(A, b)
            print("Jacobi:", format_vector(sol))
        elif choix == "2":
            sol = methode_gauss_seidel(A, b)
            print("Gauss-Seidel:", format_vector(sol))
        elif choix == "3":
            L = methode_cholesky(A)
            print("Cholesky:")
            print(format_matrix(L))
        elif choix == "4":
            L, U = methode_crout(A)
            print("Crout L:")
            print(format_matrix(L))
            print("Crout U:")
            print(format_matrix(U))
        elif choix == "5":
            L, U = methode_doolittle(A)
            print("Doolittle L:")
            print(format_matrix(L))
            print("Doolittle U:")
            print(format_matrix(U))
        elif choix == "6":
            sol = methode_gauss_pivot_partiel([row[:] for row in A], b[:])
            print("Gauss pivot partiel:", format_vector(sol))
        elif choix == "7":
            sol = methode_gauss_pivot_total([row[:] for row in A], b[:])
            print("Gauss pivot total:", format_vector(sol))
        elif choix == "0":
            print("\nAu revoir!")
            break
        else:
            print("Choix invalide.")

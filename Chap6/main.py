import math
from methods.rectangles import methode_rectangles
from methods.trapeze import methode_trapeze
from methods.simpson_1_3 import methode_simpson_1_3
from methods.simpson_3_8 import methode_simpson_3_8


def input_expression_x(prompt, default="math.sin(x)"):
    while True:
        expr = input(f"{prompt} (défaut '{default}'): ")
        if not expr.strip():
            expr = default
        try:
            x = 0
            eval(expr, {"math": math}, {"x": x})
            return expr
        except Exception as e:
            print("Expression invalide :", e)


def make_function(expr):
    def f(x):
        return eval(expr, {"math": math}, {"x": x})
    return f


def input_number(prompt, default, integer=False):
    while True:
        s = input(f"{prompt} (défaut {default}): ")
        if not s.strip():
            return int(default) if integer else default
        try:
            val = int(s) if integer else float(s)
            return val
        except ValueError:
            print("Valeur invalide")


if __name__ == "__main__":
    print("\n\t=== Chapitre 6 : Intégration numérique ===")

    expr = input_expression_x("Entrez la fonction f(x)")
    f = make_function(expr)
    a = input_number("Borne inférieure a", 0.0)
    b = input_number("Borne supérieure b", math.pi)
    n = input_number("Nombre de subdivisions n", 100, integer=True)

    while True:
        print("\n\nChoisissez une méthode :")
        print("1 - Rectangles")
        print("2 - Trapèze")
        print("3 - Simpson 1/3")
        print("4 - Simpson 3/8")
        print("0 - Quitter")

        choix = input("Votre choix : ")

        if choix == "1":
            print("Rectangles:", methode_rectangles(f, a, b, n))
        elif choix == "2":
            print("Trapèze:", methode_trapeze(f, a, b, n))
        elif choix == "3":
            print("Simpson 1/3:", methode_simpson_1_3(f, a, b, n))
        elif choix == "4":
            # ensure n multiple of 3 for Simpson 3/8
            if n % 3 != 0:
                print("Pour Simpson 3/8, n doit être multiple de 3. Ajout de 1 pour l'arrondir.")
                n_adjusted = n + (3 - n % 3)
            else:
                n_adjusted = n
            print("Simpson 3/8:", methode_simpson_3_8(f, a, b, n_adjusted))
        elif choix == "0":
            print("\nAu revoir!")
            break
        else:
            print("Choix invalide.")

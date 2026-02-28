import math
from methods.balayage import methode_balayage
from methods.dichotomie import methode_dichotomie
from methods.newton_raphson import methode_newton_raphson
from methods.secante import methode_secante
from methods.point_fixe import point_fixe


def input_expression(prompt, default, variables):
    """Ask user for a Python expression and validate it."""
    while True:
        expr = input(f"{prompt} (laisser vide pour '{default}'): ")
        if not expr.strip():
            expr = default
        try:
            test_env = {**variables}
            for k in variables:
                test_env[k] = 1
            eval(expr, {"math": math}, test_env)
            return expr
        except Exception as e:
            print("Expression invalide :", e)


def make_function(expr, argnames):
    """Return a callable that evaluates the expression with given argument names."""
    def f(*args):
        env = {"math": math}
        for name, val in zip(argnames, args):
            env[name] = val
        return eval(expr, env)
    return f


def input_interval(default_a, default_b):
    """Ask the user to enter interval bounds, with defaults."""
    try:
        a = float(input(f"Intervalle a (défaut {default_a}): ") or default_a)
        b = float(input(f"Intervalle b (défaut {default_b}): ") or default_b)
        return a, b
    except ValueError:
        print("Valeur invalide, j'utilise les défauts.")
        return default_a, default_b


def input_number(prompt, default):
    try:
        return float(input(f"{prompt} (défaut {default}): ") or default)
    except ValueError:
        print("Valeur invalide, j'utilise le défaut.")
        return default


if __name__ == "__main__":
    print("\n\t=== Chapitre 2 : Équations non linéaires ===")

    f_expr = input_expression("Entrez f(x)", "x**2 - 2", {"x": 0})
    f = make_function(f_expr, ["x"])
    df = None

    while True:
        print("\n\nChoisissez une méthode :")
        print("1 - Balayage")
        print("2 - Dichotomie")
        print("3 - Newton-Raphson")
        print("4 - Sécante")
        print("5 - Point fixe")
        print("0 - Quitter")

        choix = input("Votre choix : ")

        if choix == "1":
            a, b = input_interval(0, 2)
            n = int(input_number("Nombre de sous-intervalles pour le balayage", 10))
            print("Balayage:", methode_balayage(f, a, b, n))
        elif choix == "2":
            a, b = input_interval(0, 2)
            print("Dichotomie:", methode_dichotomie(f, a, b))
        elif choix == "3":
            if df is None:
                df_expr = input_expression("Entrez f'(x)", "2*x", {"x": 0})
                df = make_function(df_expr, ["x"])
            x0 = input_number("Point de départ x0", 1)
            print("Newton-Raphson:", methode_newton_raphson(f, df, x0))
        elif choix == "4":
            x0 = input_number("Premier point x0", 0)
            x1 = input_number("Second point x1", 2)
            print("Sécante:", methode_secante(f, x0, x1))
        elif choix == "5":
            # Paramètres
            x0 = 0
            tol = math.sqrt(1e-6)

            solution, details = point_fixe(x0, tol)

            print(f"Point fixe : {solution}")
        elif choix == "0":
            print("\nAu revoir!")
            break
        else:
            print("Choix invalide.")

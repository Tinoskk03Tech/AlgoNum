from methods.euler import methode_euler
from methods.heun import methode_heun
from methods.point_milieu import methode_point_milieu
from methods.rk4 import methode_rk4

import math


def input_ode_function(default="y - x**2 + 1"):
    while True:
        expr = input(f"Entrez f(x,y) (défaut '{default}'): ")
        if not expr.strip():
            expr = default
        try:
            # test evaluation
            x, y = 0, 0
            eval(expr, {"math": math}, {"x": x, "y": y})
            return expr
        except Exception as e:
            print("Expression invalide :", e)


def make_ode(expr):
    def f(x, y):
        return eval(expr, {"math": math}, {"x": x, "y": y})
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


def format_ode_results(xs, ys, method_name):
    """Format ODE solution as readable table."""
    print(f"\n{method_name}:")
    print("-" * 50)
    print(f"{'x':>10} | {'y':>28}")
    print("-" * 50)
    for x, y in zip(xs, ys):
        print(f"{x:10.2f} | {y:28.12f}")
    print("-" * 50)


def compare_all_methods(f, x0, y0, h, n):
    """Run and compare all ODE methods with given parameters."""
    print("\n=== Comparaison de toutes les méthodes ===")
    xs_euler, ys_euler = methode_euler(f, x0, y0, h, n)
    xs_heun, ys_heun = methode_heun(f, x0, y0, h, n)
    xs_pm, ys_pm = methode_point_milieu(f, x0, y0, h, n)
    xs_rk4, ys_rk4 = methode_rk4(f, x0, y0, h, n)
    
    print(f"\n{'x':>8} | {'Euler':>18} | {'Heun':>18} | {'Pt-milieu':>18} | {'RK4':>18}")
    print("-" * 100)
    for i in range(len(xs_euler)):
        print(f"{xs_euler[i]:8.2f} | {ys_euler[i]:18.12f} | {ys_heun[i]:18.12f} | {ys_pm[i]:18.12f} | {ys_rk4[i]:18.12f}")
    print("-" * 100)


if __name__ == "__main__":
    print("\n\t=== Chapitre 5 : Équations différentielles ===")

    expr = input_ode_function()
    f = make_ode(expr)
    x0 = input_number("Valeur initiale x0", 0.0)
    y0 = input_number("Valeur initiale y0", 0.0)
    x_end = input_number("Valeur finale x", 0.5)
    h = input_number("Pas h", 0.1)
    n = input_number("Nombre de pas n", 10, integer=True)

    while True:
        print("\n\nChoisissez une méthode :")
        print("1 - Euler")
        print("2 - Heun (RK2)")
        print("3 - Point milieu (RK2)")
        print("4 - Runge-Kutta ordre 4")
        print("5 - Comparer toutes les méthodes")
        print("0 - Quitter")

        choix = input("Votre choix : ")

        if choix == "1":
            xs, ys = methode_euler(f, x0, y0, h, n)
            format_ode_results(xs, ys, "Méthode d'Euler")
        elif choix == "2":
            xs, ys = methode_heun(f, x0, y0, h, n)
            format_ode_results(xs, ys, "Heun (Runge-Kutta 2)")
        elif choix == "3":
            xs, ys = methode_point_milieu(f, x0, y0, h, n)
            format_ode_results(xs, ys, "Point milieu (Runge-Kutta 2)")
        elif choix == "4":
            xs, ys = methode_rk4(f, x0, y0, h, n)
            format_ode_results(xs, ys, "Runge-Kutta ordre 4")
        elif choix == "5":
            compare_all_methods(f, x0, y0, h, n)
        elif choix == "0":
            print("\nAu revoir!")
            break
        else:
            print("Choix invalide.")

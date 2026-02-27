from methods.euler import methode_euler
from methods.heun import methode_heun
from methods.point_milieu import methode_point_milieu
from methods.rk4 import methode_rk4

def f(x, y):
    return y - x**2 + 1

def format_ode_results(xs, ys, method_name):
    """Format ODE solution as readable table."""
    print(f"\n{method_name}:")
    print("-" * 50)
    print(f"{'x':>10} | {'y':>28}")
    print("-" * 50)
    for x, y in zip(xs, ys):
        print(f"{x:10.2f} | {y:28.12f}")
    print("-" * 50)

def compare_all_methods():
    """Run and compare all ODE methods."""
    print("\n=== Comparaison de toutes les méthodes ===")
    xs_euler, ys_euler = methode_euler(f, 0, 0.5, 0.1, 10)
    xs_heun, ys_heun = methode_heun(f, 0, 0.5, 0.1, 10)
    xs_pm, ys_pm = methode_point_milieu(f, 0, 0.5, 0.1, 10)
    xs_rk4, ys_rk4 = methode_rk4(f, 0, 0.5, 0.1, 10)
    
    print(f"\n{'x':>8} | {'Euler':>18} | {'Heun':>18} | {'Pt-milieu':>18} | {'RK4':>18}")
    print("-" * 100)
    for i in range(len(xs_euler)):
        print(f"{xs_euler[i]:8.2f} | {ys_euler[i]:18.12f} | {ys_heun[i]:18.12f} | {ys_pm[i]:18.12f} | {ys_rk4[i]:18.12f}")
    print("-" * 100)

if __name__ == "__main__":
    print("\n\t=== Chapitre 5 : Équations différentielles ===")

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
            xs, ys = methode_euler(f, 0, 0.5, 0.1, 10)
            format_ode_results(xs, ys, "Méthode d'Euler")
        elif choix == "2":
            xs, ys = methode_heun(f, 0, 0.5, 0.1, 10)
            format_ode_results(xs, ys, "Heun (Runge-Kutta 2)")
        elif choix == "3":
            xs, ys = methode_point_milieu(f, 0, 0.5, 0.1, 10)
            format_ode_results(xs, ys, "Point milieu (Runge-Kutta 2)")
        elif choix == "4":
            xs, ys = methode_rk4(f, 0, 0.5, 0.1, 10)
            format_ode_results(xs, ys, "Runge-Kutta ordre 4")
        elif choix == "5":
            compare_all_methods()
        elif choix == "0":
            print("\nAu revoir!")
            break
        else:
            print("Choix invalide.")

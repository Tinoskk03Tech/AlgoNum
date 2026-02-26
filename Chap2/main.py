import math
from methods.balayage import methode_balayage
from methods.dichotomie import methode_dichotomie
from methods.newton_raphson import methode_newton_raphson
from methods.secante import methode_secante
from methods.interpolation_lineaire import methode_interpolation_lineaire

def f(x):
    return x**2 - 2

def df(x):
    return 2*x

if __name__ == "__main__":
    print("\n\t=== Chapitre 2 : Équations non linéaires ===")

    while True:
        print("\n\nChoisissez une méthode :")
        print("1 - Balayage")
        print("2 - Dichotomie")
        print("3 - Newton-Raphson")
        print("4 - Sécante")
        print("5 - Interpolation linéaire")
        print("0 - Quitter")

        choix = input("Votre choix : ")

        if choix == "1":
            print("Balayage:", methode_balayage(f, 0, 2, 10))
        elif choix == "2":
            print("Dichotomie:", methode_dichotomie(f, 0, 2))
        elif choix == "3":
            print("Newton-Raphson:", methode_newton_raphson(f, df, 1))
        elif choix == "4":
            print("Sécante:", methode_secante(f, 0, 2))
        elif choix == "5":
            print("Interpolation linéaire:", methode_interpolation_lineaire(f, 0, 2))
        elif choix == "0":
            print("\nAu revoir!")
            break
        else:
            print("Choix invalide.")
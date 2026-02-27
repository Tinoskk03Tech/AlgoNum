import math
from methods.rectangles import methode_rectangles
from methods.trapeze import methode_trapeze
from methods.simpson_1_3 import methode_simpson_1_3
from methods.simpson_3_8 import methode_simpson_3_8

def f(x):
    return math.sin(x)

if __name__ == "__main__":
    print("\n\t=== Chapitre 6 : Intégration numérique ===")

    while True:
        print("\n\nChoisissez une méthode :")
        print("1 - Rectangles")
        print("2 - Trapèze")
        print("3 - Simpson 1/3")
        print("4 - Simpson 3/8")
        print("0 - Quitter")

        choix = input("Votre choix : ")

        if choix == "1":
            print("Rectangles:", methode_rectangles(f, 0, math.pi, 100))
        elif choix == "2":
            print("Trapèze:", methode_trapeze(f, 0, math.pi, 100))
        elif choix == "3":
            print("Simpson 1/3:", methode_simpson_1_3(f, 0, math.pi, 100))
        elif choix == "4":
            print("Simpson 3/8:", methode_simpson_3_8(f, 0, math.pi, 99))
        elif choix == "0":
            print("\nAu revoir!")
            break
        else:
            print("Choix invalide.")

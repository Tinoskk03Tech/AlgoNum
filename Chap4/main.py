from methods.lagrange import methode_lagrange, coeffs_lagrange
from methods.newton import methode_interpolation_newton, calculer_coefficients_newton, convertir_newton_en_poly_standard
from methods.moindres_carres import methode_moindres_carres
from methods.helpers import formater_polynome
from fractions import Fraction


def format_coeff_for_display(coeff):
    """Format polynomial coefficient as a decimal number."""
    try:
        frac = Fraction(coeff).limit_denominator()
        return f"{float(frac):.6f}"
    except:
        return f"{float(coeff):.6f}"


def format_poly_with_fractions(coeffs):
    """Format polynomial with decimal coefficients."""
    parts = []
    for i in range(len(coeffs) - 1, -1, -1):
        c_float = float(coeffs[i])
        
        if abs(c_float) < 1e-10:
            continue
        
        sign = ' - ' if c_float < 0 else ' + '
        c_abs = f"{abs(c_float):.6f}"
        
        if i == 0:
            term = c_abs
        elif i == 1:
            term = f"{c_abs}x"
        else:
            term = f"{c_abs}x^{i}"
        
        parts.append(sign + term)
    
    if not parts:
        return "0"
    
    result = "".join(parts)
    if result.startswith(' + '):
        result = result[3:]
    elif result.startswith(' - '):
        result = '-' + result[3:]
    return result.strip()


def input_points(default_xs=[0,1,2], default_ys=[1,2,0]):
    """Prompt for abscisses and ordonnées once at the start.
    Accept space‑separated values or a Python list; commas are treated like
    spaces so the user does **not** need to type brackets.
    """
    while True:
        xs_str = input(f"Abscisses xs (séparées par espaces ou virgules, défaut {default_xs}): ")
        if not xs_str.strip():
            xs = default_xs[:]
        else:
            try:
                s = xs_str.replace(',', ' ')
                parts = s.split()
                xs = [float(x) for x in parts]
            except Exception as e:
                print("Expression invalide :", e)
                continue
        ys_str = input(f"Ordonnées ys (même longueur, séparées par espaces ou virgules, défaut {default_ys}): ")
        if not ys_str.strip():
            ys = default_ys[:]
        else:
            try:
                s = ys_str.replace(',', ' ')
                parts = s.split()
                ys = [float(y) for y in parts]
            except Exception as e:
                print("Expression invalide :", e)
                continue
        if len(xs) != len(ys):
            print("Les listes doivent avoir la même longueur.")
            continue
        return xs, ys


def input_eval_point(default=1.5):
    try:
        return float(input(f"Point d'évaluation x (défaut {default}): ") or default)
    except ValueError:
        print("Valeur invalide, j'utilise la valeur par défaut.")
        return default


if __name__ == "__main__":
    print("\n\t=== Chapitre 4 : Interpolation ===")

    # read points once
    xs, ys = input_points()
    x_val = input_eval_point()

    while True:
        print("\n\nChoisissez une méthode :")
        print("1 - Lagrange")
        print("2 - Newton")
        print("3 - Moindres carrés")
        print("0 - Quitter")

        choix = input("Votre choix : ")

        if choix == "1":

            val = methode_lagrange(xs, ys, x_val)
            print("Lagrange:", val)
            coeffs = coeffs_lagrange(xs, ys)
            print("Polynôme P(x) =", format_poly_with_fractions(coeffs))
        elif choix == "2":
            val = methode_interpolation_newton(xs, ys, x_val)
            print("Newton:", val)
            coef = calculer_coefficients_newton(xs, ys)
            poly = convertir_newton_en_poly_standard(xs, coef)
            print("Polynôme P(x) =", format_poly_with_fractions(poly))
        elif choix == "3":
            a, b = methode_moindres_carres(xs, ys)
            print(f"Moindres carrés: y ≈ {a:.6f}x + {b:.6f}")
        elif choix == "0":
            print("\nAu revoir!")
            break
        else:
            print("Choix invalide.")

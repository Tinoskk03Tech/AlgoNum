from methods.lagrange import methode_lagrange, coeffs_lagrange
from methods.newton import methode_interpolation_newton, calculer_coefficients_newton, convertir_newton_en_poly_standard
from methods.moindres_carres import methode_moindres_carres
from methods.helpers import formater_polynome
from fractions import Fraction

def format_coeff_for_display(coeff):
    """Format polynomial coefficient as a readable number."""
    frac = Fraction(coeff).limit_denominator()
    if frac.denominator == 1:
        return str(frac.numerator)
    return str(frac)

def format_poly_with_fractions(coeffs):
    """Format polynomial with fractional coefficients."""
    parts = []
    for i in range(len(coeffs) - 1, -1, -1):
        c = format_coeff_for_display(coeffs[i])
        
        if c == '0' or float(Fraction(coeffs[i]).limit_denominator()) == 0:
            continue
        
        sign = ' - ' if float(Fraction(coeffs[i]).limit_denominator()) < 0 else ' + '
        c_abs = format_coeff_for_display(abs(float(Fraction(coeffs[i]).limit_denominator())))
        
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

if __name__ == "__main__":
    print("\n\t=== Chapitre 4 : Interpolation ===")

    while True:
        print("\n\nChoisissez une méthode :")
        print("1 - Lagrange")
        print("2 - Newton")
        print("3 - Moindres carrés")
        print("0 - Quitter")

        choix = input("Votre choix : ")

        xs = [0,1,2]
        ys = [1,2,0]

        if choix == "1":
            val = methode_lagrange(xs, ys, 1.5)
            print("Lagrange:", val)
            coeffs = coeffs_lagrange(xs, ys)
            print("Polynôme P(x) =", format_poly_with_fractions(coeffs))
        elif choix == "2":
            val = methode_interpolation_newton(xs, ys, 1.5)
            print("Newton:", val)
            coef = calculer_coefficients_newton(xs, ys)
            poly = convertir_newton_en_poly_standard(xs, coef)
            print("Polynôme P(x) =", format_poly_with_fractions(poly))
        elif choix == "3":
            a, b = methode_moindres_carres(xs, ys)
            print(f"Moindres carrés: y ≈ {a}x + {b}")
        elif choix == "0":
            print("\nAu revoir!")
            break
        else:
            print("Choix invalide.")

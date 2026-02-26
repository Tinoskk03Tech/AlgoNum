"""Fonctions utilitaires pour Chap4"""


def formater_polynome(coeffs, precision=4):
    """Crée une représentation textuelle d'un polynôme."""
    equation_parts = []
    for i in range(len(coeffs) - 1, -1, -1):
        coeff = coeffs[i]
        
        if abs(coeff) < 1e-9:
            continue
            
        signe = " - " if coeff < 0 else " + "
        coeff_abs = abs(round(coeff, precision))

        if i == 0:
            term = str(coeff_abs)
        elif i == 1:
            term = f"{coeff_abs}x"
        else:
            term = f"{coeff_abs}x^{i}"
        
        equation_parts.append(signe + term)
        
    if not equation_parts:
        return "0.0"

    equation = "".join(equation_parts)
    if equation.startswith(" + "):
        equation = equation[3:]
    elif equation.startswith(" - "):
        equation = "-" + equation[3:]
        
    return equation.strip()

def methode_interpolation_lineaire(f, a, b):
    """
    Méthode d'interpolation linéaire : on trace la droite entre (a,f(a)) et (b,f(b)).
    """
    print(f"Points: ({a}, {f(a)}), ({b}, {f(b)})")
    return (f(b)*a - f(a)*b) / (f(b) - f(a))

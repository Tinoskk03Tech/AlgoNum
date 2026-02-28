# Méthode du point fixe pour f(x) = x^3 - 2x - 5
# Transformation choisie : g(x) = (2x + 5)^(1/3)

import math

def g(x):
    """Fonction de transformation pour la méthode du point fixe"""
    return (2*x + 5)**(1/3)

def point_fixe(x0, tol, max_iter=1000):
    """
    Méthode du point fixe
    x0 : valeur initiale
    tol : tolérance d'arrêt
    max_iter : nombre maximum d'itérations
    """
    iterations = []
    x = x0
    for i in range(max_iter):
        x_next = g(x)
        iterations.append((i+1, x, x_next, abs(x_next - x)))
        
        if abs(x_next - x) < tol:
            print(f"Convergence atteinte en {i+1} itérations.")
            return x_next, iterations
        print(f"Iteration {i+1}: x={x:.6f}, g(x)={x_next:.6f}, |g(x)-x|={abs(x_next - x):.2e}")
        x = x_next
    
    print("Nombre maximum d'itérations atteint sans convergence.")
    return x, iterations

# Paramètres
x0 = 0
tol = math.sqrt(1e-6)

solution, details = point_fixe(x0, tol)

print(f"Solution approchée : {solution}")

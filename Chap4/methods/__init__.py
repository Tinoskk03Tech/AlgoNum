"""Chapitre IV : Interpolation et Approximation"""
from .lagrange import methode_lagrange, coeffs_lagrange
from .newton import methode_interpolation_newton, calculer_coefficients_newton, convertir_newton_en_poly_standard
from .moindres_carres import methode_moindres_carres
from .helpers import formater_polynome

__all__ = ['methode_lagrange', 'coeffs_lagrange', 'methode_interpolation_newton', 'calculer_coefficients_newton', 
           'convertir_newton_en_poly_standard', 'methode_moindres_carres', 'formater_polynome']

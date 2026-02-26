"""Chapitre VI : Équations différentielles"""
from .euler import methode_euler
from .heun import methode_heun
from .point_milieu import methode_point_milieu
from .rk4 import methode_rk4

__all__ = ['methode_euler', 'methode_heun', 
           'methode_point_milieu', 'methode_rk4']

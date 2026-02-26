"""Chapitre V : Intégration numérique"""
from .rectangles import methode_rectangles
from .trapeze import methode_trapeze
from .simpson_1_3 import methode_simpson_1_3
from .simpson_3_8 import methode_simpson_3_8

__all__ = ['methode_rectangles', 'methode_trapeze', 
           'methode_simpson_1_3', 'methode_simpson_3_8']

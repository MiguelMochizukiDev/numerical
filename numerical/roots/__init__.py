"""
roots/__init__.py
Autor: Miguel Mochizuki Silva
Descricao:
Modulo de metodos iterativos para encontrar raizes de funcoes nao-lineares.
"""

from .base import RootFinder
from .bisection import Bisection
from .false_position import FalsePosition
from .newton import Newton

__all__ = [
    "RootFinder",
    "Bisection",
    "FalsePosition",
    "Newton",
]

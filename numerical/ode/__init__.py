"""
edo/__init__.py
Autor: Miguel Mochizuki Silva
Descricao:
Modulo de metodos numericos para resolver equacoes diferenciais ordinarias (EDOs).
"""

from .base import ODESolver
from .euler import Euler
from .rk4 import RungeKutta

__all__ = [
    "ODESolver",
    "Euler",
    "RungeKutta",
]

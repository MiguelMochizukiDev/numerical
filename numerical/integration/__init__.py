"""
integration/__init__.py
Autor: Miguel Mochizuki Silva
Descricao:
Modulo de metodos de integracao numerica.
"""

from .base import Integrator
from .riemann import Riemann
from .trapezoid import Trapezoid
from .simpson import Simpson

__all__ = [
    "Integrator",
    "Riemann",
    "Trapezoid",
    "Simpson",
]

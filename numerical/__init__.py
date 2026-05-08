"""
numerical/__init__.py
Autor: Miguel Mochizuki Silva
Descricao:
Biblioteca de metodos numericos para computacao cientifica em Python.
"""

from .roots import *
from .integration import *
from .differentiation import *
from .ode import *
from .types import *
from .exceptions import *
from .result import *

__all__ = [
    # Submodules
    "roots",
    "integration",
    "differentiation",
    "types",
    "exceptions",
    "result",

    # Root-finding
    "RootFinder",
    "Bisection",
    "FalsePosition",
    "Newton",

    # Integration
    "Integrator",
    "Riemann",
    "Trapezoid",
    "Simpson",

    # Differentiation
    "finite_difference",

    # ODE Solvers
    "ODESolver",
    "Euler",
    "RungeKutta",

    # Types
    "ScalarFunction",
    "Tolerance",
    "MaxIterations",

    # Exceptions
    "NumericalError",
    "ConvergenceError",
    "BracketingError",
    "ValidationError",

    # Results
    "IterationResult",
    "RootSolution",
]

__version__ = "1.0.0"
__author__ = "Miguel Mochizuki Silva"

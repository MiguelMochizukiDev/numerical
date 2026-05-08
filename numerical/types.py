"""
types.py
Autor: Miguel Mochizuki Silva
Descricao:
Define type aliases uteis para a biblioteca numerica.
"""

from typing import Callable

# Type aliases para funcoes matematicas
ScalarFunction = Callable[[float], float]
"""Funcao que mapeia um escalar (float) para outro escalar (float)."""

VectorFunction = Callable[[list[float]], list[float]]
"""Funcao que mapeia um vetor para outro vetor."""

ODEFunction = Callable[[float, float], float]
"""Funcao que mapeia um par (t, y) para a derivada dy/dt."""

# Type aliases para tolerancia e limite de iteracoes
Tolerance = float
"""Tolerancia para convergencia (tipicamente 1e-6, 1e-9, etc)."""

MaxIterations = int
"""Numero maximo de iteracoes permitidas."""

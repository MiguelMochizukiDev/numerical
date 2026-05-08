"""
result.py
Autor: Miguel Mochizuki Silva
Descricao:
Define estruturas de dados para resultados de metodos numericos.
"""

from dataclasses import dataclass


@dataclass(slots=True)
class IterationResult:
    """
    Representa o resultado de uma iteracao em um metodo de root-finding.
    """
    iteration: int
    approximation: float
    residual: float
    converged: bool


@dataclass(slots=True)
class RootSolution:
    """
    Representa a solucao final de um problema de root-finding.
    """
    root: float
    residual: float
    iterations: int
    converged: bool
    method: str

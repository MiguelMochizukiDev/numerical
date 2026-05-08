"""
euler.py
Autor: Miguel Mochizuki Silva
Descricao:
Implementa o metodo de Euler para resolver equacoes diferenciais ordinarias.
"""

from .base import ODESolver

class Euler(ODESolver):
    """
    Implementacao do metodo de Euler para resolver EDOs.
    """

    def step(self, t: float, y: float) -> float:
        """
        Executa um passo de integracao numerica usando o metodo de Euler.

        Args:
            t: Tempo atual.
            y: Valor atual da solucao.

        Returns:
            Aproximacao da solucao no proximo passo.
        """
        return y + self.f(t, y) * self.dt

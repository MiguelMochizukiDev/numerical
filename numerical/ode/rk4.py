"""
rk4.py
Autor: Miguel Mochizuki Silva
Descricao:
Implementa o metodo de RK4 (Runge-Kutta de quarta ordem) para resolver equacoes diferenciais ordinarias.
"""

from .base import ODESolver

class RungeKutta(ODESolver):
    """
    Implementacao do metodo de Runge-Kutta de quarta ordem para resolver EDOs.
    """

    def step(self, t: float, y: float) -> float:
        """
        Executa um passo de integracao numerica usando o metodo de Runge-Kutta.

        Args:
            t: Tempo atual.
            y: Valor atual da solucao.

        Returns:
            Aproximacao da solucao no proximo passo.
        """
        k1 = self.f(t, y)
        k2 = self.f(t + self.dt / 2, y + self.dt * k1 / 2)
        k3 = self.f(t + self.dt / 2, y + self.dt * k2 / 2)
        k4 = self.f(t + self.dt, y + self.dt * k3)

        return y + (self.dt / 6) * (k1 + 2 * k2 + 2 * k3 + k4)

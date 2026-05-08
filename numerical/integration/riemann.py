"""
riemann.py
Autor: Miguel Mochizuki Silva
Descricao:
Implementa a regra de Riemann (retangulos a esquerda) para integracao numerica.
"""

from .base import Integrator


class Riemann(Integrator):
    """
    Implementa a soma de Riemann para integracao numerica.
    """

    def compute(self) -> float:
        """
        Calcula a integral usando a regra de Riemann.
        """
        h = (self.b - self.a) / self.n
        total = 0.0

        for i in range(self.n):
            x_i = self.a + i * h
            total += self.f(x_i)

        return total * h

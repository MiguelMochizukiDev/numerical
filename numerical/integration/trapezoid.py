"""
trapezoid.py
Autor: Miguel Mochizuki Silva
Descricao:
Implementa a regra do Trapezoid para integracao numerica.
"""

from .base import Integrator


class Trapezoid(Integrator):
    """
    Implementa a regra do Trapezoid para integracao numerica.
    """

    def compute(self) -> float:
        """
        Calcula a integral usando a regra do Trapezoid.
        """
        h = (self.b - self.a) / self.n
        total = 0.5 * (self.f(self.a) + self.f(self.b))

        for i in range(1, self.n):
            x_i = self.a + i * h
            total += self.f(x_i)

        return total * h

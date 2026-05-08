"""
simpson.py
Autor: Miguel Mochizuki Silva
Descricao:
Implementa a regra de Simpson para integracao numerica.
"""

from .base import Integrator
from ..exceptions import ValidationError


class Simpson(Integrator):
    """
    Implementa a regra de Simpson para integracao numerica.
    """

    def _validate_parameters(self) -> None:
        """
        Valida que n e par (obrigatorio para Simpson).

        Raises:
            ValidationError: Se n e impar.
        """
        if self.n % 2 != 0:
            raise ValidationError(
                f"Numero de subintervalos {self.n} deve ser par para a regra de Simpson. "
                f"Use n = {self.n + 1}."
            )

    def compute(self) -> float:
        """
        Calcula a integral usando a regra de Simpson.
        """
        h = (self.b - self.a) / self.n
        total = self.f(self.a) + self.f(self.b)

        for i in range(1, self.n):
            x_i = self.a + i * h
            if i % 2 == 0:
                # Indices pares: coeficiente 2
                total += 2 * self.f(x_i)
            else:
                # Indices impares: coeficiente 4
                total += 4 * self.f(x_i)

        return total * h / 3

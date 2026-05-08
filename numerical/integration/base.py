"""
base.py
Autor: Miguel Mochizuki Silva
Descricao:
Define a classe base abstrata para metodos de integracao numerica
"""

from abc import ABC, abstractmethod
from ..types import ScalarFunction
from ..exceptions import ValidationError


class Integrator(ABC):
    """
    Classe abstrata base para metodos de integracao numerica.
    """

    def __init__(
        self,
        f: ScalarFunction,
        a: float,
        b: float,
        n: int
    ):
        """
        Inicializa o integrador.

        Args:
            f: Funcao a ser integrada
            a: Limite inferior de integracao
            b: Limite superior de integracao
            n: Numero de subintervalos

        Raises:
            ValidationError: Se os parametros sao invalidos
        """
        self.f = f
        self.a = a
        self.b = b
        self.n = n

        # Validacao basica
        if a >= b:
            raise ValidationError(f"Limite inferior {a} deve ser menor que limite superior {b}")
        if n <= 0:
            raise ValidationError(f"Numero de subintervalos {n} deve ser positivo")

        self._validate_parameters()

    def _validate_parameters(self) -> None:
        """
        Valida parametros especificos do metodo.
        Sobrescrever em subclasses para validacoes adicionais.
        """
        pass

    @abstractmethod
    def compute(self) -> float:
        """
        Calcula a integral numericamente.

        Returns:
            Aproximacao numerica da integral.
        """
        pass

"""
base.py
Autor: Miguel Mochizuki Silva
Descricao:
Define a classe base para solvers de equacoes diferenciais ordinarias.
"""

from abc import ABC, abstractmethod

from ..types import ODEFunction


class ODESolver(ABC):
    """
    Classe base abstrata para solvers de equacoes diferenciais ordinarias (ODEs).
    """

    def __init__(
        self,
        f: ODEFunction,
        y0: float,
        t0: float = 0.0,
        tf: float = 1.0,
        n: int = 100
    ):
        """
        Inicializa o solver da EDO.

        Args:
            f: Funcao da EDO.
            y0: Condicao inicial.
            t0: Tempo inicial.
            tf: Tempo final.
            n: Numero de passos de integracao.

        Raises:
            ValueError: Se os parametros sao invalidos.
        """

        if n <= 0:
            raise ValueError(
                "n deve ser maior que zero."
            )

        if tf <= t0:
            raise ValueError(
                "tf deve ser maior que t0."
            )

        self.f = f

        self.y0 = y0

        self.t0 = t0
        self.tf = tf

        self.n = n

        self.dt = (tf - t0) / n

    @abstractmethod
    def step(
        self,
        t: float,
        y: float
    ) -> float:
        """
        Executa um passo de integracao numerica.

        Args:
            t: Tempo atual.
            y: Valor atual da solucao.

        Returns:
            Aproximacao da solucao no proximo passo.
        """
        pass

    def solve(self) -> list[tuple[float, float]]:
        """
        Resolve numericamente a EDO.

        Returns:
            Lista de pares (t, y).
        """

        t = self.t0
        y = self.y0

        solution = [(t, y)]

        for _ in range(self.n):

            y = self.step(t, y)

            t += self.dt

            solution.append((t, y))

        return solution

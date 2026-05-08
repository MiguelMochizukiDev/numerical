"""
base.py
Autor: Miguel Mochizuki Silva
Descricao:
Define a classe base abstrata para metodos de root-finding.
"""

from abc import ABC, abstractmethod
from typing import Iterator

from ..result import IterationResult, RootSolution
from ..exceptions import ConvergenceError
from ..types import ScalarFunction


class RootFinder(ABC):
    """
    Classe abstrata base para metodos de busca de raizes.
    """

    def __init__(
        self,
        f: ScalarFunction,
        tol: float = 1e-6,
        max_iter: int = 1000
    ):
        """
        Inicializa o solver de root-finding.

        Args:
            f: Funcao para a qual encontrar raizes
            tol: Tolerancia para convergencia (padrao: 1e-6)
            max_iter: Numero maximo de iteracoes (padrao: 1000)
        """
        self.f = f
        self.tol = tol
        self.max_iter = max_iter

        self.iteration = 0
        self.has_converged = False
        self._last_result: IterationResult | None = None

    def __iter__(self) -> Iterator[IterationResult]:
        """Torna a classe iteravel, retornando a propria instancia."""
        return self

    @abstractmethod
    def __next__(self) -> IterationResult:
        """
        Executa a proxima iteracao do metodo

        Deve ser implementada por subclasses com a logica especifica.
        Deve levantar StopIteration quando convergir ou atingir max_iter.

        Returns:
            IterationResult com os detalhes da iteracao.
        """
        pass

    def steps(self) -> Iterator[IterationResult]:
        """
        Produz as iteracoes intermediarias ate convergencia.

        Yields:
            IterationResult para cada iteracao intermediaria.

        Raises:
            ConvergenceError: Se nao convergir em max_iter iteracoes.
        """
        try:
            for result in self:
                yield result
        except StopIteration:
            pass

        if not self.has_converged:
            raise ConvergenceError(
                f"Metodo nao convergiu em {self.iteration} iteracoes. "
                f"Tolerancia: {self.tol}, Residuo final: {self._last_result.residual if self._last_result else 'N/A'}"
            )

    def solve(self) -> RootSolution:
        """
        Resolve o problema de root-finding completamente.

        Executa todas as iteracoes ate convergencia ou limite de iteracoes.

        Returns:
            RootSolution com a raiz encontrada e estatisticas.

        Raises:
            ConvergenceError: Se nao convergir em max_iter iteracoes.
        """
        # Reseta o estado para permitir multiplas chamadas
        self.iteration = 0
        self.has_converged = False
        self._last_result = None

        for result in self.steps():
            self._last_result = result

        # Garante que convergiu
        if not self.has_converged or self._last_result is None:
            raise ConvergenceError(
                f"Algoritmo falhou apos {self.iteration} iteracoes."
            )

        return RootSolution(
            root=self._last_result.approximation,
            residual=self._last_result.residual,
            iterations=self._last_result.iteration + 1,
            converged=self._last_result.converged,
            method=self.__class__.__name__
        )

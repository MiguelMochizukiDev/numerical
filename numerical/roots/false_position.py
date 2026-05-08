"""
false_position.py
Autor: Miguel Mochizuki Silva
Descricao:
Implementa o metodo da falsa posicao para root-finding.
"""

from ..types import ScalarFunction
from ..result import IterationResult
from .base import RootFinder
from .utils import bracket_root


class FalsePosition(RootFinder):
    """
    Implementa o metodo da falsa posicao para encontrar raizes.
    """

    def __init__(
        self,
        f: ScalarFunction,
        a: float,
        b: float,
        tol: float = 1e-6,
        max_iter: int = 1000,
        max_search: int = 100
    ):
        """
        Inicializa o solver de Falsa Posicao.

        Args:
            f: Funcao para a qual encontrar raiz
            a: Limite inferior do intervalo inicial
            b: Limite superior do intervalo inicial
            tol: Tolerancia para convergencia (padrao: 1e-6)
            max_iter: Numero maximo de iteracoes (padrao: 1000)
            max_search: Iteracoes de busca para bracketing (padrao: 100)
        """
        super().__init__(f, tol, max_iter)

        # Procura um intervalo com mudanca de sinal
        self.a, self.b = bracket_root(f, a, b, max_search)

    def __next__(self) -> IterationResult:
        """Executa a proxima iteracao da falsa posicao."""
        if self.has_converged or self.iteration >= self.max_iter:
            raise StopIteration

        # Calcula o ponto de intersecao da reta com o eixo x
        fa = self.f(self.a)
        fb = self.f(self.b)

        c = (self.a * fb - self.b * fa) / (fb - fa)
        fc = self.f(c)

        # Verifica convergencia
        converged = abs(fc) < self.tol
        if converged:
            self.has_converged = True

        # Atualiza o intervalo: mantem o subintervalo com mudanca de sinal
        if fa * fc < 0:
            self.b = c
        else:
            self.a = c

        result = IterationResult(
            iteration=self.iteration,
            approximation=c,
            residual=abs(fc),
            converged=converged
        )

        self._last_result = result
        self.iteration += 1

        return result

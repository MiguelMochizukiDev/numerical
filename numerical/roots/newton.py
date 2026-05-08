"""
newton.py
Autor: Miguel Mochizuki Silva
Descricao:
Implementa o metodo de Newton-Raphson para root-finding.

Metodo de Newton-Raphson:
- Requer a funcao f e sua derivada f'
- Taxa de convergencia: quadratica (muito rapida)
- Nao requer intervalo com mudanca de sinal
- Pode nao convergir se a derivada e zero ou se a aproximacao inicial e ruim
"""

from ..types import ScalarFunction
from ..result import IterationResult
from .base import RootFinder
from ..differentiation import finite_difference


class Newton(RootFinder):
    """
    Implementa o metodo de Newton-Raphson para encontrar raizes.
    """

    def __init__(
        self,
        f: ScalarFunction,
        a: float,
        b: float,
        df: ScalarFunction | None = None,
        tol: float = 1e-6,
        max_iter: int = 1000
    ):
        """
        Inicializa o solver de Newton-Raphson.

        Args:
            f: Funcao para a qual encontrar raiz
            a: Limite inferior (usado para gerar aproximacao inicial)
            b: Limite superior (usado para gerar aproximacao inicial)
            df: Derivada da funcao (opcional, sera calculada numericamente se omitida)
            tol: Tolerancia para convergencia (padrao: 1e-6)
            max_iter: Numero maximo de iteracoes (padrao: 1000)
        """
        super().__init__(f, tol, max_iter)

        # Usa a derivada fornecida ou calcula numericamente
        self.df = df if df is not None else finite_difference(f)

        # Aproximacao inicial: ponto medio do intervalo
        self.x = (a + b) / 2

    def __next__(self) -> IterationResult:
        """Executa a proxima iteracao de Newton-Raphson."""
        if self.has_converged or self.iteration >= self.max_iter:
            raise StopIteration

        fx = self.f(self.x)
        dfx = self.df(self.x)

        # Verifica se a derivada e zero (metodo falha)
        if dfx == 0:
            raise ValueError(
                f"Derivada e zero em x = {self.x}. O metodo de Newton falha neste ponto."
            )

        # Calcula a proxima aproximacao
        x_new = self.x - fx / dfx

        # Verifica convergencia pelo residuo
        residual = abs(self.f(x_new))
        converged = residual < self.tol

        if converged:
            self.has_converged = True

        self.x = x_new

        result = IterationResult(
            iteration=self.iteration,
            approximation=x_new,
            residual=residual,
            converged=converged
        )

        self._last_result = result
        self.iteration += 1

        return result

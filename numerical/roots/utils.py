"""
utils.py
Autor: Miguel Mochizuki Silva
Descricao:
Funcoes utilitarias para metodos de root-finding.
"""

from ..types import ScalarFunction
from ..exceptions import BracketingError


def bracket_root(
    f: ScalarFunction,
    a: float,
    b: float,
    max_search: int = 100
) -> tuple[float, float]:
    """
    Procura um intervalo [a, b] onde ocorre mudanca de sinal da funcao.

    Usa uma estrategia de expansao simetrica: comeca do intervalo [a, b]
    e expande em ambas as direcoes ate encontrar uma mudanca de sinal.

    Args:
        f: Funcao para a qual procurar intervalo
        a: Limite inferior inicial
        b: Limite superior inicial
        max_search: Numero maximo de iteracoes de busca (padrao: 100)

    Returns:
        Tupla (a, b) onde f(a) * f(b) < 0, indicando mudanca de sinal.

    Raises:
        BracketingError: Se nao encontrar intervalo valido em max_search iteracoes.
    """
    for iteration in range(max_search):
        if f(a) * f(b) < 0:
            return a, b

        a -= 1
        b += 1

    raise BracketingError(
        f"Nao foi possivel encontrar um intervalo valido em {max_search} iteracoes. "
        f"Tente usar valores iniciais mais proximos a raiz."
    )

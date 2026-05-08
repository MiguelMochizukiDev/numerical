"""
finite_difference.py
Autor: Miguel Mochizuki Silva
Descricao:
Implementa metodos de diferenciacao numerica usando diferencas finitas.
"""

from ..types import ScalarFunction


def finite_difference(
    f: ScalarFunction,
    h: float = 1e-5,
    method: str = "central"
) -> ScalarFunction:
    """
    Calcula a derivada numerica de uma funcao usando diferencas finitas.

    Args:
        f: Funcao da qual calcular a derivada
        h: Passo para a diferenca finita (padrao: 1e-5)
        method: Tipo de diferenca ("central", "forward", "backward")

    Returns:
        Funcao que representa a derivada numerica de f

    Raises:
        ValueError: Se o metodo e desconhecido
    """
    if method == "central":
        def derivative(x: float) -> float:
            """
            Diferenca central: f'(x) ~ [f(x+h) - f(x-h)] / (2h)
            Taxa de convergencia: O(h^2)
            """
            return (f(x + h) - f(x - h)) / (2 * h)

    elif method == "forward":
        def derivative(x: float) -> float:
            """
            Diferenca progressiva: f'(x) ~ [f(x+h) - f(x)] / h
            Taxa de convergencia: O(h)
            """
            return (f(x + h) - f(x)) / h

    elif method == "backward":
        def derivative(x: float) -> float:
            """
            Diferenca regressiva: f'(x) ~ [f(x) - f(x-h)] / h
            Taxa de convergencia: O(h)
            """
            return (f(x) - f(x - h)) / h

    else:
        raise ValueError(
            f"Metodo desconhecido: {method}. "
            f"Use 'central' (padrao), 'forward', ou 'backward'."
        )

    return derivative

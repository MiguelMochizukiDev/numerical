"""
exceptions.py
Autor: Miguel Mochizuki Silva
Descricao:
Define as excecoes customizadas da biblioteca numerica.
"""


class NumericalError(Exception):
    """Excecao base para erros numericos na biblioteca."""
    pass


class ConvergenceError(NumericalError):
    """Excecao levantada quando um metodo nao converge dentro das iteracoes permitidas."""
    pass


class BracketingError(NumericalError):
    """Excecao levantada quando nao e possivel encontrar um intervalo valido para root-finding."""
    pass


class ValidationError(NumericalError):
    """Excecao levantada quando a validacao de parametros falha."""
    pass

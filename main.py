"""
main.py
Autor: Miguel Mochizuki Silva

Descricao:
Programa principal para demonstrar o pacote numerical.
"""

import numerical


def quadratic_function(x: float) -> float:
    """
    Funcao de teste:
        f(x) = x^2 - 2
    """
    return x**2 - 2


def ode_function(t: float, y: float) -> float:
    """
    EDO de teste:
        dy/dt = -2y + 1
    """
    return -2 * y + 1


def demo_root_finding() -> None:
    """
    Demonstra metodos de busca de raiz.
    """

    print("=" * 60)
    print("ROOT FINDING")
    print("=" * 60)

    solver = numerical.Newton(
        quadratic_function,
        0.0,
        2.0
    )

    print("\nIteracoes:\n")

    for step in solver.steps():

        print(
            f"[{step.iteration}] "
            f"x = {step.approximation:.10f} | "
            f"residual = {step.residual:.10e}"
        )

    result = solver.solve()

    print("\nResultado final:\n")

    print(
        f"raiz = {result.root:.10f}\n"
        f"residual = {result.residual:.10e}\n"
        f"iteracoes = {result.iterations}\n"
        f"convergiu = {result.converged}"
    )


def demo_differentiation() -> None:
    """
    Demonstra diferenciacao numerica.
    """

    print("\n" + "=" * 60)
    print("DIFFERENTIATION")
    print("=" * 60)

    derivative = numerical.finite_difference(
        quadratic_function
    )

    x = 1.0

    print(
        f"\nf'({x}) = {derivative(x):.10f}"
    )


def demo_integration() -> None:
    """
    Demonstra integracao numerica.
    """

    print("\n" + "=" * 60)
    print("INTEGRATION")
    print("=" * 60)

    integrator = numerical.Simpson(
        quadratic_function,
        0.0,
        2.0,
        n=10
    )

    result = integrator.compute()

    print(
        f"\nIntegral = {result:.10f}"
    )


def demo_ode() -> None:
    """
    Demonstra resolucao de EDO.
    """

    print("\n" + "=" * 60)
    print("ORDINARY DIFFERENTIAL EQUATIONS")
    print("=" * 60)

    solver = numerical.RungeKutta(
        ode_function,
        y0=1.0,
        t0=0.0,
        tf=5.0,
        n=100
    )

    solution = solver.solve()

    print("\nSolucao:\n")

    for t, y in solution:

        print(
            f"t = {t:.2f} | "
            f"y = {y:.6f}"
        )


def main() -> None:
    """
    Executa todas as demonstracoes.
    """

    demo_root_finding()

    demo_differentiation()

    demo_integration()

    demo_ode()


if __name__ == "__main__":
    main()

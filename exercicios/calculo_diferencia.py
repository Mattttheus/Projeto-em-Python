from sympy import symbols, diff # type: ignore

x = symbols('x')
funcao = x**2 + 3*x

derivada = diff(funcao, x)

print(derivada)
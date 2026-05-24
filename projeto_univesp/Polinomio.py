import numpy as np

print("=== CALCULADORA DE POLINÔMIOS ===")

while True:
    print("\nEscolha uma opção:")
    print("1 - Somar polinômios")
    print("2 - Multiplicar polinômios")
    print("3 - Encontrar raízes")
    print("4 - Calcular valor do polinômio")
    print("5 - Sair")

    opcao = input("Digite a opção: ")

    if opcao == "1":
        print("\nDigite os coeficientes do primeiro polinômio")
        p1 = list(map(float, input(
            "Exemplo (2x²+3x+1 → 2 3 1): "
        ).split()))

        print("Digite os coeficientes do segundo polinômio")
        p2 = list(map(float, input(
            "Exemplo (x²+5x+4 → 1 5 4): "
        ).split()))

        resultado = np.polyadd(p1, p2)

        print("Resultado da soma:")
        print(resultado)

    elif opcao == "2":
        print("\nDigite os coeficientes do primeiro polinômio")
        p1 = list(map(float, input(
            "Exemplo (x+2 → 1 2): "
        ).split()))

        print("Digite os coeficientes do segundo polinômio")
        p2 = list(map(float, input(
            "Exemplo (x+3 → 1 3): "
        ).split()))

        resultado = np.polymul(p1, p2)

        print("Resultado da multiplicação:")
        print(resultado)

    elif opcao == "3":
        print("\nDigite os coeficientes do polinômio")
        coef = list(map(float, input(
            "Exemplo (x²-5x+6 → 1 -5 6): "
        ).split()))

        raizes = np.roots(coef)

        print("Raízes do polinômio:")
        print(raizes)

    elif opcao == "4":
        print("\nDigite os coeficientes do polinômio")
        coef = list(map(float, input(
            "Exemplo (2x²+3x+1 → 2 3 1): "
        ).split()))

        x = float(input("Digite o valor de x: "))

        resultado = np.polyval(coef, x)

        print(f"Resultado do polinômio para x={x}: {resultado}")

    elif opcao == "5":
        print("Programa encerrado!")
        break

    else:
        print("Opção inválida! Tente novamente.")
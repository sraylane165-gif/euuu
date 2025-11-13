import math

a = float(input("Digite o valor de a: "))

if a == 0:
    print("Isso não é uma equação do segundo grau! Encerrando o programa.")
else:
    b = float(input("Digite o valor de b: "))
    c = float(input("Digite o valor de c: "))

    delta = b**2 - 4*a*c

    print(f"\nDelta = {delta}")

    if delta < 0:
        print("A equação não possui raízes reais")
    elif delta == 0:
        raiz = -b / (2 * a)
        print(f"A equação possui apenas uma raiz real: {raiz:.2f}")
    else:
        raiz1 = (-b + math.sqrt(delta)) / (2 * a)
        raiz2 = (-b - math.sqrt(delta)) / (2 * a)
        print(f"A equação possui duas raízes reais:")
        print(f"x1 = {raiz1:.2f}")
        print(f"x2 = {raiz2:.2f}")

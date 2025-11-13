n1 = float(input("Digite o primeiro número: "))
n2 = float(input("Digite o segundo número: "))

print("\nEscolha a operação que deseja realizar:")
print("1 - Soma (+)")
print("2 - Subtração (-)")
print("3 - Multiplicação (*)")
print("4 - Divisão (/)")

opcao = input("Digite o número da operação: ")

if opcao == "1":
    resultado = n1 + n2
    operacao = "soma"
elif opcao == "2":
    resultado = n1 - n2
    operacao = "subtração"
elif opcao == "3":
    resultado = n1 * n2
    operacao = "multiplicação"
elif opcao == "4":
    if n2 != 0:
        resultado = n1 / n2
        operacao = "divisão"
    else:
        print("Erro: não é possível dividir por zero ")
        exit()
else:
    print("Operação inválida!")
    exit()

print(f"\nO resultado da {operacao} é: {resultado}")

if resultado % 2 == 0:
    print("→ O resultado é PAR.")
else:
    print("→ O resultado é ÍMPAR.")

if resultado > 0:
    print("→ O resultado é POSITIVO.")
elif resultado < 0:
    print("→ O resultado é NEGATIVO.")
else:
    print("→ O resultado é ZERO (nem positivo, nem negativo).")

if resultado == int(resultado):
    print("→ O resultado é INTEIRO.")
else:
    print("→ O resultado é DECIMAL.")


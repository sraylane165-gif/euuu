print("=== Hipermercado Tabajara ===")
print("Tipos de carne disponíveis:")
print("1 - Filé Duplo")
print("2 - Alcatra")
print("3 - Picanha")

opcao = input("Escolha o tipo de carne (1, 2 ou 3): ")
quantidade = float(input("Quantos Kg você vai levar? "))
pagamento = input("Vai pagar com o cartão Tabajara? (sim/não): ").strip().lower()

if opcao == "1":
    tipo_carne = "Filé Duplo"
    preco_kg = 4.90 if quantidade <= 5 else 5.80
elif opcao == "2":
    tipo_carne = "Alcatra"
    preco_kg = 5.90 if quantidade <= 5 else 6.80
elif opcao == "3":
    tipo_carne = "Picanha"
    preco_kg = 6.90 if quantidade <= 5 else 7.80
else:
    print("Opção inválida! ")
    exit()

preco_total = quantidade * preco_kg
desconto = 0

if pagamento == "sim":
    desconto = preco_total * 0.05
    preco_final = preco_total - desconto
    tipo_pagamento = "Cartão Tabajara"
else:
    preco_final = preco_total
    tipo_pagamento = "Outro método"

print("\n=== Cupom Fiscal ===")
print(f"Tipo de carne: {tipo_carne}")
print(f"Quantidade: {quantidade:.2f} Kg")
print(f"Preço por Kg: R$ {preco_kg:.2f}")
print(f"Tipo de pagamento: {tipo_pagamento}")
print(f"Valor total: R$ {preco_total:.2f}")
print(f"Desconto: R$ {desconto:.2f}")
print(f"Valor final a pagar: R$ {preco_final:.2f}")

litros = float(input("Quantos litros você quer abastecer? "))
tipo = input("Tipo de combustível (A - Álcool, G - Gasolina): ").upper()

preco_alcool = 1.90
preco_gasolina = 2.50

if tipo == "A":
    preco_base = preco_alcool
    if litros <= 20:
        desconto = 0.03
    else:
        desconto = 0.05
elif tipo == "G":
    preco_base = preco_gasolina
    if litros <= 20:
        desconto = 0.04
    else:
        desconto = 0.06
else:
    print("Tipo de combustível inválido ")
    exit()

valor_sem_desconto = litros * preco_base
valor_desconto = valor_sem_desconto * desconto
valor_final = valor_sem_desconto - valor_desconto

print("\n--- Recibo ---")
print(f"Tipo de combustível: {'Álcool' if tipo == 'A' else 'Gasolina'}")
print(f"Quantidade: {litros} L")
print(f"Preço por litro: R$ {preco_base:.2f}")
print(f"Desconto aplicado: {desconto * 100:.0f}%")
print(f"Valor total a pagar: R$ {valor_final:.2f}")
print("Responda apenas com 'sim' ou 'não'")

 


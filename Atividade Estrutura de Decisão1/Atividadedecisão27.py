morangos_kg = float(input("Quantos Kg de morangos você vai levar? "))
macas_kg = float(input("Quantos Kg de maçãs você vai levar? "))

if morangos_kg <= 5:
    preco_morango = 2.50
else:
    preco_morango = 2.20

if macas_kg <= 5:
    preco_maca = 1.80
else:
    preco_maca = 1.50

total_morango = morangos_kg * preco_morango
total_maca = macas_kg * preco_maca
peso_total = morangos_kg + macas_kg
valor_total = total_morango + total_maca

if peso_total > 8 or valor_total > 25:
    valor_total *= 0.90 

print(f"Morango: {morangos_kg:.2f} Kg - R$ {total_morango:.2f}")
print(f"Maçã: {macas_kg:.2f} Kg - R$ {total_maca:.2f}")
print(f"Peso total: {peso_total:.2f} Kg")
print(f"Valor total a pagar: R$ {valor_total:.2f}")

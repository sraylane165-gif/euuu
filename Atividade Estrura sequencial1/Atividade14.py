peso = float(input("Peso dos peixes (kg): "))
excesso = max(0, peso - 50)
multa = excesso * 4
print("Excesso:", excesso, "kg")
print("Multa a pagar: R$", multa)

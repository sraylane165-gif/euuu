area = float(input("Tamanho da área a ser pintada (m²): "))
litros = area / 3
latas = -(-litros // 18)  # arredonda pra cima
preco = latas * 80
print("Latas necessárias:", int(latas))
print("Preço total: R$", preco)


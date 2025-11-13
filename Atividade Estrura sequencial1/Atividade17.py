import math
area = float(input("Tamanho da área a ser pintada (m²): "))
litros = area / 6 * 1.1  # 10% de folga
latas = math.ceil(litros / 18)
galoes = math.ceil(litros / 3.6)
preco_latas = latas * 80
preco_galoes = galoes * 25
print("\nApenas latas: {} latas - R${}".format(latas, preco_latas))
print("Apenas galões: {} galões - R${}".format(galoes, preco_galoes))
# Mistura
latas_mistura = math.floor(litros / 18)
resto = litros % 18
galoes_mistura = math.ceil(resto / 3.6)
preco_mistura = (latas_mistura * 80) + (galoes_mistura * 25)
print("Mistura: {} latas e {} galões - R${}".format(latas_mistura, galoes_mistura, preco_mistura))


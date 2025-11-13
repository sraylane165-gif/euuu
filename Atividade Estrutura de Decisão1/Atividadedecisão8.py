p1 = float(input("Digite o preço do primeiro produto: "))
p2 = float(input("Digite o preço do segundo produto: "))
p3 = float(input("Digite o preço do terceiro produto: "))

menor = min(p1, p2, p3)

if menor == p1:
    print("Compre o primeiro produto.")
elif menor == p2:
    print("Compre o segundo produto.")
else:
    print("Compre o terceiro produto.")

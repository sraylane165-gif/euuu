a = float(input("Digite o primeiro lado: "))
b = float(input("Digite o segundo lado: "))
c = float(input("Digite o terceiro lado: "))

if (a + b > c) and (a + c > b) and (b + c > a):
    print("\nOs lados formam um triângulo!")

    if a == b == c:
        print("Tipo: Equilátero (três lados iguais)")
    elif a == b or a == c or b == c:
        print("Tipo: Isósceles (dois lados iguais)")
    else:
        print("Tipo: Escaleno (todos os lados diferentes)")
else:
    print("\nOs valores informados NÃO formam um triângulo")

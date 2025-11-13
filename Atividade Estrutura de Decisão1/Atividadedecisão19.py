numero = int(input("Digite um número inteiro menor que 1000: "))

if numero < 0 or numero >= 1000:
    print("Valor inválido! Digite um número entre 0 e 999.")
else:
    centenas = numero // 100
    dezenas = (numero % 100) // 10
    unidades = numero % 10

    partes = []  

    if centenas > 0:
        partes.append(f"{centenas} {'centena' if centenas == 1 else 'centenas'}")

    if dezenas > 0:
        partes.append(f"{dezenas} {'dezena' if dezenas == 1 else 'dezenas'}")

    if unidades > 0:
        partes.append(f"{unidades} {'unidade' if unidades == 1 else 'unidades'}")

    if len(partes) == 3:
        resultado = f"{partes[0]}, {partes[1]} e {partes[2]}"

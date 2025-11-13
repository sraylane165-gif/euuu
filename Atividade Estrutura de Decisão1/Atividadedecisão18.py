dia = int(input("Digite o dia: "))
mes = int(input("Digite o mês: "))
ano = int(input("Digite o ano: "))

dias_no_mes = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

if (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0):
    dias_no_mes[1] = 29  

if mes < 1 or mes > 12:
    print("Data inválida(mês inexistente)")
elif dia < 1 or dia > dias_no_mes[mes - 1]:
    print("Data inválida(dia fora do intervalo)")
else:
    print(f"A data {dia:02d}/{mes:02d}/{ano} é válida ")

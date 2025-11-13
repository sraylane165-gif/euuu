valor_hora = float(input("Digite o valor da sua hora de trabalho: R$ "))
horas_trabalhadas = float(input("Digite quantas horas você trabalhou no mês: "))

salario_bruto = valor_hora * horas_trabalhadas

if salario_bruto <= 900:
    ir = 0
    percentual_ir = 0
elif salario_bruto <= 1500:
    ir = salario_bruto * 0.05
    percentual_ir = 5
elif salario_bruto <= 2500:
    ir = salario_bruto * 0.10
    percentual_ir = 10
else:
    ir = salario_bruto * 0.20
    percentual_ir = 20

sindicato = salario_bruto * 0.03
fgts = salario_bruto * 0.11
total_descontos = ir + sindicato
salario_liquido = salario_bruto - total_descontos

print("\n--- Folha de Pagamento ---")
print(f"Salário Bruto: R$ {salario_bruto:.2f}")
print(f"(-) IR ({percentual_ir}%): R$ {ir:.2f}")
print(f"(-) Sindicato (3%): R$ {sindicato:.2f}")
print(f"FGTS (11%): R$ {fgts:.2f}")
print(f"Total de descontos: R$ {total_descontos:.2f}")
print(f"Salário Líquido: R$ {salario_liquido:.2f}")

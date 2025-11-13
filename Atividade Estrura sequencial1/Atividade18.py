tamanho = float(input("Tamanho do arquivo (MB): "))
velocidade = float(input("Velocidade do link (Mbps): "))
tempo = (tamanho * 8) / (velocidade * 60)
print("Tempo aproximado de download:", round(tempo, 2), "minutos")
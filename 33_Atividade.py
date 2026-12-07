import math

# Entrada da resistência do termístor
#R = float(input("Digite a resistência do termístor (ohms): "))

# Cálculo da temperatura em Celsius usando o logaritmo natural
#TC = (1 / ((1 / 298.15) + (1 / 3950) * math.log(R / 10000))) - 273.15

#print(f"Temperatura: {TC:.2f} °C")
# Apresentação
print("Programa para covertera leitura de um sensor")
print()

# Entrada de dados
r = float(input("Informe a resistência media: "))

# Processamento 
temperatura = 1  (298.15 ** -1 + 3950 ** -1 * math.log)
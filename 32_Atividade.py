import math

cateto_adjacente = float(input("Digite o valor do cateto adjacente: "))
cateto_oposto = float(input("Digite o valor do cateto oposto: "))

# Calculando a hipotenusa
hipotenusa = math.sqrt(cateto_adjacente**2 + cateto_oposto**2)

print(f"A medida da hipotenusa é: {hipotenusa:.2f}")
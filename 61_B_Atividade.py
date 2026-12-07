#Apresentção
print("Algoritimo que solicita 15 numeros inteiros, para verificar sé é positivo ou negativo e suas quantidades")

positivos = 0
negativos = 0
zeros = 0
i = 1

while i <= 15:
    numero = int(input(f"Digite o {i}º número inteiro: "))
    
    if numero > 0:
        positivos += 1
    elif numero < 0:
        negativos += 1
    else:
        zeros += 1
    i += 1
print("\n--- Resultado (for) ---")
print(f"Quantidade de positivos: {positivos}")
print(f"Quantidade de negativos: {negativos}")
print(f"Quantidade de zeros: {zeros}")


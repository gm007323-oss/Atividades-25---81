entrada = input("Digite um número: ")

try:
    numero = float(entrada)
    print(f"O dobro é: {numero * 2}")
except ValueError:
    print("Valor inválido.")
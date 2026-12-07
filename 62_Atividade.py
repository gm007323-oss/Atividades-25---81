print("Programa para multiplicar dois valores")
print("Como uma sequncia de soma")
print()

valor1 = int(input("Informe o primeiro termo da multiplicação:"))
valor2 = int(input("Informe o segundo termo da multiplicação:"))

i = 1
soma = 0

while i <= valor1:
    soma = soma + valor2
    i = i + 1

print()
print(f"Resultado é: {soma}")
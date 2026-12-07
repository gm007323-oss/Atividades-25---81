import math

def calcular_raiz(x, n):
    return x ** (1 / n)

print("Algoritmo para calcular a raiz de índice 'n' de um número x qualquer")

x = float(input("Informe o valor x: "))
n = float(input("Informe o valor n: "))
print()

resultado = calcular_raiz(x, n)

print(f"A raiz de índice {n} de {x} é: {resultado:.5f}")
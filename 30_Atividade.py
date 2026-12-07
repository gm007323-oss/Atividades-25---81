import math 
# Apresentação
print ("Algoritimo para calcular a raiz de índice “n” de um número x qualquer")

# Entrada de dados
x = float(input("Informe o valor x:"))
n = float(input("Informe o valor n:"))
print ()

# Processamento de dados
resultado = x ** (1 / n)

# Saida de Dados
print(f"A raiz de índice {n} de {x} é: {resultado:.5f}")

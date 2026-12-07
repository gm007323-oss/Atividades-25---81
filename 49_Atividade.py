# Aprsentação 
print("==========================================")
print (" Algoritmo que verifica se é possivel fazer um triângulo")
print()
# Entrada de dados
x = float(input("Informe o primeiro valor:"))
y = float(input("Informe o segundo valor:"))
z = float(input("Informe o terceiro valor:"))

print()
# Processamento de dados e saida de dados
if (x + y > z) and (x + z > y) and (y + z > x):
    print("É possivel  fazer esse triângulo!")
else:
    print("Não é possivel fazer esse triângulo!")
print("==========================================")
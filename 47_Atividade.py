# Aprsentação 
print("==========================================")
print (" Algoritmo que calcula o índice de massa corporal (IMC)")
print()
# Entrada de dados
altura = float(input("Informe a sua altura:"))
peso = float(input("Informe o seu peso:"))

print()
# Processamento de dados e saida de dados
imc = peso / (altura ** 2)

if imc < 18.5:
    print("Você está abaixo do peso!")
elif imc <= 25:
    print("Você está com o peso ideal!")
else:
    print("Você esta a cima do peso!")

print("==========================================")
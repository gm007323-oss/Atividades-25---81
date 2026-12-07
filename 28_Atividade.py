# Aprsentação 
print (" algoritmo que leia a idade de uma pessoa expressa em anos, meses e dias e mostre-a expressa apenas em dias")
print()
# Entrada de dados
anos = int(input("Digite os anos: "))
meses = int(input("Digite os meses: "))
dias = int(input("Digite os dias: "))

# Processamento de dados
total_dias = (anos * 365) + (meses * 30) + dias

#Saida de dados
print(f"A idade expressa apenas em dias é: {total_dias}")
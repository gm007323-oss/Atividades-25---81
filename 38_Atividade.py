# Aprsentação 
print("==========================================")
print (" Algoritmo para ver o desconto conforme idade")
print()
# Entrada de dados
valor = float(input("Informe o valor da compra:"))
idade = float(input("Informe o idade da compra:"))
print()
# Processamento de dados e saida de dados
if idade <= 45:
    desconto = valor * idade/100
    valorf = valor - desconto
    print(f"O seu valor final com desconto é: {valorf:.2f}")
else:
    desconto = valor * 45/100
    valorf = valor - desconto
    print(f"O seu valor final com desconto é: {valorf:.2f}")
print("==========================================")
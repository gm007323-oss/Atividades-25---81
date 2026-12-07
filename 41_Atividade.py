# Aprsentação 
print("==========================================")
print (" Algoritmo para ver quanto o cliente deve pagar dependendo ")
print()
# Entrada de dados
gb = float(input("Informe a quantidade de GB utilizados:"))
print()
# Processamento de dados e saida de dados
if gb > 100:
    valor_dc = (gb - 100) * 5 
    valorf = valor_dc + 55
    print(f"O valor final a pagar com acresimo é: R$: {valorf:.2f}")
else:
    print("Valor a pagar: (R$:55,00)")
    
print("==========================================")
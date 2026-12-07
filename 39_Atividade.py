# Aprsentação 
print("==========================================")
print (" Algoritmo para ver o desconto conforme idade")
print()
# Entrada de dados
meio_pg = int(input("Informe o meio de pagamento (1 = dinheiro ou 2 = cartão):"))
valor = float(input("Informe o valor da compra:"))
print()
# Processamento de dados e saida de dados
if meio_pg == 1:
    desconto = valor * (3 / 100) 
    valorf = valor - desconto
    print(f"O valor a pagar com desconto é: {valorf:.2f}")
else:
    print(f"O valor a pagar é: {valor:.2f}")
    
print("==========================================")
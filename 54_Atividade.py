# Aprsentação 
print("==========================================")
print (" Algoritmo que pede qual plano o cliente deseja e mostra os preços")
print()
# Entrada de dados
plano = input("Informe qual plano você que assinar, plano (A) de 300 Mbps ou o plano (B) de 600 Mbps:")

print()
# Processamento de dados e saida de dados
if plano == "A":
    roteador = input("Você vai querer a opção (A) de alugar o roteador , ou a opção (B) usar o um roteador proprio , escolha entre A ou B:")
    if roteador == "A" :
        print("O valor a ser pago é R$ 105,00!")
        print()
    elif roteador == "B" : 
        print("O valor a ser pago é de R$ 95,00!")
        print()
    else:
        print("Opção escolhida inválida!")
        print()
elif plano == "B":
    fidelidade = input("Deseja cintratar com o plano de fidelidade? (A) Sim ou (B) Não: ")
    if fidelidade == "A":
        print("O valor a ser pago é R$ 120,00!")
        print()
    elif fidelidade == "B":
        print("O valor a ser pago é R$ 150,00!")
        print()
    else:
        print("Opção inválida!")
        print()

print("==========================================")
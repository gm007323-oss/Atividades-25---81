# Apresentação
print("==========================================")
print(" Algoritmo que pede qual plano o cliente deseja e mostra os valores")
print()

# Entrada de dados
plano = input("Informe qual plano você quer assinar, plano (A) Básico ou plano (B) Completo: ")

print()

# Processamento de dados e saída de dados
if plano == "A":
    sms = input("Deseja adicionar o envio de SMS ilimitado? (A) Sim ou (B) Não: ")
    print()
    if sms == "A":
        print("O valor a ser pago é R$ 70,00!")
    elif sms == "B":
        print("O valor a ser pago é R$ 60,00!")
    else:
        print("Opção inválida!")

elif plano == "B":
    roaming = input("Deseja adicionar roaming internacional em todos os países? (A) Sim ou (B) Não: ")
    print()
    if roaming == "A":
        print("O valor a ser pago é R$ 125,00!")
    elif roaming == "B":
        print("O valor a ser pago é R$ 95,00!")
    else:
        print("Opção inválida!")

else:
    print("Plano inválido!")

print()
print("==========================================")
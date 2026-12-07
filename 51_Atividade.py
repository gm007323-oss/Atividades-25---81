# Aprsentação 
print("==========================================")
print (" Algoritmo que verifica se você tem que fazer o alistamento obrigatrorio!")
print()
# Entrada de dados
genero = (input("O seu genero masculinho(M) ou feminino(F):"))

print()
# Processamento de dados e saida de dados
if genero == "F" :
    print("Você não precisa fazer o alistamento!")
elif genero == "M":
    idade = int (input("Informe a sua idade:"))
    if idade >= 18:
        x = idade - 18
        print(f"Você deviater feito a {x:.0f} anos! ")
    else:
        print("Você deve fazer o alistamento obrigatorio!")


print("==========================================")
def numero_para_dobro (numero):

    do_bro = (numero * 2) - 1
    return do_bro 

print("Programa para pedir 2 numero inteiros tirar seu dobro e subtrair 1 desse valores ")
print()

n1 = float(input("Informe a 1º  numero :"))
n2 = float(input("Informe a 2º  numero :"))

dobro1 = numero_para_dobro (n1)
dobro2 = numero_para_dobro (n2)

print(f"O dobro e - 1 do 1º numero é   = {dobro1: .2f} ")
print(f"O dobro e - 1 do 2º numero é   = {dobro2: .2f} ")
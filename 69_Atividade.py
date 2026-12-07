def inversao_numero (numero):
    '''  '''
    inverso =  1 / numero
    return inverso 

print("algoritmo que solicite 4 números (que podem ter casas decimais) e que calcule o inverso destes números")
print()

numero1 = float(input("Informe o 1º  numero :"))
numero2 = float(input("Informe o 2º  numero :"))
numero3 = float(input("Informe o 3º  numero :"))
numero4 = float(input("Informe o 4º  numero :"))

inverso1 = inversao_numero (numero1)
inverso2 = inversao_numero (numero2)
inverso3 = inversao_numero (numero3)
inverso4 = inversao_numero (numero4)

print()

print("====================================")
print(f"O 1º inverso é = {inverso1: .2f}")
print(f"O 2º inverso é = {inverso2: .2f}")
print(f"O 3º inverso é = {inverso3: .2f}")
print(f"O 4º inverso é = {inverso4: .2f}")
print("====================================")
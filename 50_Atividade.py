# Aprsentação 
print("==========================================")
print (" Algoritmo que verifica se é possivel fazer um triângulo")
print()
# Entrada de dados
ano = float(input("Informe o ano em que você naceu:"))

print()
# Processamento de dados e saida de dados
if ano < 1940:
    print("Tu é cuiudo!!!!")
else:
    if (ano >= 1940) and (ano <= 1959):
        print("Você é da geração Baby Boomer!")
    else:
        if (ano >= 1960) and (ano <= 1979):
            print("Você é da geração x!")
        else:
            if (ano >= 1980) and (ano <= 1994):
                print("Você é da geração y!")
            else:
                if (ano >= 1995) and (ano <= 2009):
                    print("Você é da geração z!")
                else:
                            if (ano >= 2010) and (ano <= 2024):
                                print("Você é da geração Alpha!")  
                            else:
                                print("você é da geração dos Betinha!")  


print("==========================================")
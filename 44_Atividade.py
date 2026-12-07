# Aprsentação 
print("==========================================")
print (" Algoritmo para ver a temperatura do chimarão")
print()
# Entrada de dados
temp = float(input("Infrome a temperatura da água:"))
print()
# Processamento de dados e saida de dados
if 64 <= temp <=76:
    print("A temperatura da água esta perfeita!")
else:
    if temp > 76:
        print("A água está pelando de qunte!")
    else:
        if temp < 65:
            print("A água está fria!")
print("==========================================")
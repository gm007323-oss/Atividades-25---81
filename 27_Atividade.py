# Apresentação
print ("Algoritimo para converter medidas em pés para metros")
print()
# Entrada de dados
distancia_km = float(input("Informe a distancia em Km:"))
print()

# Processamento de dados
mt = distancia_km / 1.609344
mn = distancia_km / 1.852
# Saida de Dados
print (f"A distância em milhas terrestres é: {mt: .2f}")
print()
print (f"A distância em milhas nauticas é: {mn: .2f} ")

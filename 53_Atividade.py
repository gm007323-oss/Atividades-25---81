# Apresentação
print("Algoritmo para calcular o peso cúbico")

# Entrada de dados 
formato = input("Informe o formato do pacote (R para retangular ou C para cilíndrico): ")
peso_fisico = float(input("Informe o peso físico da mercadoria (em kg): "))

peso_cubico = 0.0

# # Processamento de dados e saida de dados
if formato == "R":
    altura = float(input("Informe a altura (em cm): "))
    largura = float(input("Informe a largura (em cm): "))
    comprimento = float(input("Informe o comprimento (em cm): "))
    
    peso_cubico = (altura * largura * comprimento) / 6000

elif formato == "C":
    diametro = float(input("Informe o diâmetro da base (em cm): "))
    comprimento = float(input("Informe o comprimento/altura (em cm): "))

    peso_cubico = (diametro ** 2 * comprimento) / 6000

else:
    print("Formato inválido!")


if formato in ["R", "C"]:
    print(f"\nPeso físico: {peso_fisico:.2f} kg")
    print(f"Peso cúbico: {peso_cubico:.2f} kg")
    
    # Define o peso cobrado (o maior entre o físico e o cúbico)
    peso_taxado = max(peso_fisico, peso_cubico)
    print(f"Peso a ser considerado para frete: {peso_taxado:.2f} kg")
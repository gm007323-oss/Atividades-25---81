import math 
# Apresentação
print ("Algoritimo para calcular a aréa da superficie do cone")

# Entrada de dados
r = float (input("Informe o Raio do cone:"))
s = float (input("Informe a geratiz do cone:"))
print ()
# Processamento de dados
area = math.pi * r * s + math.pi * r**2

# Saida de Dados
print (f"A area é = {area: .2f} ")

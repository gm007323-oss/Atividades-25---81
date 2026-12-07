import math 
# Apresentação
print ("Algoritimo para  determinar qual a distância máxima que uma antena seria capaz de cobrir, em condições ideais, conhecendo-se a sua altura")

def calcular_alcance_antena():
  h = float(input("Digite a altura da antena (m): "))

  if h <= 0:
    print("A altura deve ser maior que zero.")
    return

  d = 3.57 * math.sqrt(h)

  print(f"Alcance máximo ideal: {d:.2f} km")


calcular_alcance_antena()
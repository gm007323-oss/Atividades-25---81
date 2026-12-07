import math

def temp_exat(temp_cafeteira, temp_ambiente, tempo):
    temp_cafe = (temp_cafeteira - temp_ambiente) * math.exp(-0.08 * tempo) + temp_ambiente
    return temp_cafe


temp_cafeteira = float(input("Informe a temperatura da cafeteira (°C): "))
temp_ambiente = float(input("Informe a temperatura ambiente (°C): "))
tempo = float(input("Informe o tempo que o café ficou parado na xícara (minutos): "))

temp_final = temp_exat(temp_cafeteira, temp_ambiente, tempo)

print(f"A temperatura do café é: {temp_final:.2f} °C")

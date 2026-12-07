import math

valor = input("Informe um valor para calcular a raiz: ")

try: 
    numero = float(valor)
    if numero < 0 :
        raise ValueError("Não exixte raiz quadrada de número negativo no conjunto dos reais. ")

    raiz = math.sqrt (numero)
    print(f"A raiz do valor é {raiz}")

except Exception:
    print("Valor invalido. ")

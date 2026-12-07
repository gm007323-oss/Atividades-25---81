pares = 0
impares = 0

while True:
    numero = int(input("Digite um número inteiro (ou 0 para sair): "))
    
   
    if numero == 0:
        break
    
    
    if numero % 2 == 0:
        pares += 1
    else:
        impares += 1

print("\n--- Resultado ---")
print(f"Quantidade de números pares: {pares}")
print(f"Quantidade de números ímpares: {impares}")
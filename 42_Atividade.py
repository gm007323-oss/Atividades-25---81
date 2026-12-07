# Apresentção
print("Algoritimo para calcular o valor da conta de agua")

# Entrada de dados
consumo = float(input("Digite o consumo de energia do mês (kWh): "))

# Processamento e saida
if consumo <= 150:
    valor_da_conta = consumo * 0.9568
else:
    valor_da_conta = consumo * 1.0674

print(f"Consumo: {consumo:.2f} kWh")
print(f"Valor da conta: R$ {valor_da_conta:.2f}")
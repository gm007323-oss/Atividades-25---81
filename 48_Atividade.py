# Aprsentação 
print("==========================================")
print (" Algoritmo que calcula o índice de massa corporal (IMC)")
print()
# Entrada de dados
sigla = input("Digite a sigla do estado (ex: SP, RS, AM): ").strip().upper()

# Mapeamento dos estados por região
norte = ["AC", "AP", "AM", "PA", "RO", "RR", "TO"]
nordeste = ["AL", "BA", "CE", "MA", "PB", "PE", "PI", "RN", "SE"]
centro_oeste = ["DF", "GO", "MT", "MS"]
sudeste = ["ES", "MG", "RJ", "SP"]
sul = ["PR", "RS", "SC"]

print()
# Processamento de dados e saida de dados
if sigla in norte:
    print(f"O estado {sigla} pertence à Região Norte.")
elif sigla in nordeste:
    print(f"O estado {sigla} pertence à Região Nordeste.")
elif sigla in centro_oeste:
    print(f"O estado {sigla} pertence à Região Centro-Oeste.")
elif sigla in sudeste:
    print(f"O estado {sigla} pertence à Região Sudeste.")
elif sigla in sul:
    print(f"O estado {sigla} pertence à Região Sul.")
else:
    print("Sigla inválida. Por favor, digite uma sigla com 2 letras válidas.")

print("==========================================")
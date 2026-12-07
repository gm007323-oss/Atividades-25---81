# Aprsentação 
print("==========================================")
print (" Algoritmo para ver o sub do atleta")
print()
# Entrada de dados
idade = float(input("Informe a idade do atleta:"))
print()
# Processamento de dados e saida de dados
if idade <= 5:
    print("O atleta se classifica como pré-mirim")
elif 6 <= idade <= 7:
    print("O atleta se classifica como Mirim")
elif 8 <= idade <= 11:
    print("O atleta se classifica como infantil")
elif 12 <= idade <= 15:
    print("O atleta se classifica como Infanto")
elif 16 <= idade <= 17:
    print("O atleta se classifica como Juvenil")
elif idade <= 18:
    print("O atleta se classifica como Adulto")
print("==========================================")
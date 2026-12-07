def determinar_categoria(idade):
    if idade <= 5:
        return "pré-mirim"
    elif 6 <= idade <= 7:
        return "Mirim"
    elif 8 <= idade <= 11:
        return "infantil"
    elif 12 <= idade <= 15:
        return "Infanto"
    elif 16 <= idade <= 17:
        return "Juvenil"
    else:
        return "Adulto"

for i in range(1, 4):
    idade = float(input(f"Informe a idade do {i}º atleta: "))
    categoria = determinar_categoria(idade)
    print(f"O atleta se classifica como {categoria}\n")
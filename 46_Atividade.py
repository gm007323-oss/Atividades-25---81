# Aprsentação 
print("==========================================")
print (" Algoritmo para ver o percentual de acertos de um aluno em uma prova")
print()
# Entrada de dados
qntd_q = float(input("Informe a quantidade de questões da prova:"))
qntd_a = float(input("Informe a quantidade de acertos da prova:"))
print()
# Processamento de dados e saida de dados
porcentagem = (qntd_a/qntd_q)* 100
if porcentagem >= 80:
    print("Parabéns!")
elif porcentagem >= 70:
    print("Você foi bem, mas estude mais.")
elif porcentagem >= 50:
    print("Voce precisa estudar mais!")
else:
    print("Você precisa estudar BEM mais!")
print("==========================================")
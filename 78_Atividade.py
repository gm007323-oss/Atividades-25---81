import formulas

while True:
    print("\n===== MENU =====")
    print("1 - Esfera")
    print("2 - Cone")
    print("3 - Cubo")
    print("4 - Prisma regular")
    print("5 - Cilindro")
    print("6 - Pirâmide de base quadrada")
    print("7 - Sair")

    opcao = int(input("Escolha uma opção: "))

    if opcao == 1:
        r = float(input("Digite o raio: "))
        print(f"Área da esfera: {formulas.area_esfera(r):.2f}")

    elif opcao == 2:
        r = float(input("Digite o raio: "))
        h = float(input("Digite a altura: "))
        print(f"Área do cone: {formulas.area_cone(r, h):.2f}")

    elif opcao == 3:
        a = float(input("Digite o lado: "))
        print(f"Área do cubo: {formulas.area_cubo(a):.2f}")

    elif opcao == 4:
        l = float(input("Digite o comprimento: "))
        w = float(input("Digite a largura: "))
        h = float(input("Digite a altura: "))
        print(f"Área do prisma: {formulas.area_prisma(l, w, h):.2f}")

    elif opcao == 5:
        r = float(input("Digite o raio: "))
        h = float(input("Digite a altura: "))
        print(f"Área do cilindro: {formulas.area_cilindro(r, h):.2f}")

    elif opcao == 6:
        a = float(input("Digite o lado da base: "))
        h = float(input("Digite a altura: "))
        print(f"Área da pirâmide: {formulas.area_piramide(a, h):.2f}")

    elif opcao == 7:
        print("Programa encerrado.")
        break

    else:
        print("Opção inválida.")
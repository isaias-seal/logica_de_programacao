#laço de repetição 
while True:
    #menu
    print("1 - calcular média do aluno")
    print("2 - sair do programa")
    opçao = input("opção desejada:").strip()

    match opçao:
        case "1":
            aluno = input("Informe o nome do aluno:").strip().title()
            nota1 = int(input("Informe a 1 nota:"))
            nota2 = int(input ("Informe 2 nota:"))
            media = (nota1+ nota2) /2

            print(f"meédia do (aluno) e {media:.2f}")

            if media >= 7:
                print(f"{aluno}está aprovado. ")
            else:
                print(f"{aluno} está reprovado.")
            continue
        case "2":
            print("Programa encerrado.")
            break
        
        case _:
           print("Opção inválida")
    



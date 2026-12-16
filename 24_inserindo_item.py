import os 


# lista
nomes = []

os.system("cls")
while True:
    print ("1 - Inserir novo nome")
    print("2 - Exibir lista")
    print("3 - Sair do prograna")
    opcao = input('Opção desejada:').strip()
    os.system("cls")
    match opcao:
     case"1":
        nome = input("Informe o novo nome:").strip().title()

        # Insere o nome na lista
        nomes.append(nome)

        os.system("cls")
        print("Nome cadastrado com sucesso!")
        continue
     case "2":
          for I,nome in enumerate(nomes, start= 1):
             print(f"{1} nome: {nome}")
          continue
     case "3":
          break
     case _:
            print("Opção invalida.")
            continue
    

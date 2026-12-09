while True:
    print("1 - calcular imc")
    print("2 - sair do programa")
    try:
        opcao = input("opção desejada:")

        match opcao:
            case "1":
                nome = input("Informe seu nome:").strip().title()
                massa = float(input("informe a massa em kg:"))
                altura = float(input("Informe a altura em metro: "))
                imc = massa (altura **2)

                print(f"valor do imc de (nome)e (imc: 2f)")
                continue
            case "2":
                break
            case _:
                print("Opção invalida")
                continue
    except Exception as e:
        print(f"Não foi possível calcular o imc. (e).")        
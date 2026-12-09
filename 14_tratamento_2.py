try:
    nome = input("INforme seu nome:").strip().title()
    idade = int(input("Informe sua idade: "))
    altura = float(input("Informe sua altura:"))

    print(f"Nome{nome}")
    print(f"idade[idade]")
    print("faltura{altura}")
except Exception as e:
    print(f"Não foi possivel verificar as informações. {e}.")
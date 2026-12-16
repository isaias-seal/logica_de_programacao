# TODO axe_04.py
# crie um programa em que usuário monta uma lista de nomes de 
# pessoas, e o programa exibe alista em ordem alfbetica.

nomes = []

while True:
    nome = input("Digite um nome:(ou fim para encerrar):")
    if nome.lower() == "fim":
        break
    nomes.append(nome)

nomes.sort()
print("Lista em orde alfabética:")
for nome in nomes:
    print(nome)

import os


os.system("cls")

#Lista
cidades =[
    "Rio de Janeiro",
    "Goiânia",
    "Cuiaba",
    "fortaleza",
    "Brasília",
    "Natal",
    ]

# Exibe a lista em ordem alfabética
cidades.sort()

# Exibe a lista em ordem alfabética
for cidade in cidades:
    print(cidade)
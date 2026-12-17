import os


# Lista de dicionário
usuario = [
{
    'nome': "Fulano",
    'idade': 27
},
{
    'nome': "Cicrano",
    'idade': 29
},
{

    'nome': "Beltrano",
    'idade': 30
},
]

for usuario in usuario:
    for chave, valor in usuario.items():
        print(f"{chave.capitalize()}:{valor}")
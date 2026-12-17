import os 


# Biblioteca de dicionário
usuario = {
    'nome': "Isaías Seal",
    'idade': 27,
    'email':"isaiasd077@gmail.com",
    'cpf': "077.233.244-88"
}

os.system("cls")
0
# Exibe data por dado
print(f"Nome: {usuario.get('nome')}")
print(f"Idade: {usuario.get('idade')}anos")
print(f"E-mail: {usuario.get('email')}")
print(f"CPF: {usuario.get('cpf')}")

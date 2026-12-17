
# TODO exe_es.py
# Crie um programa em que o usuário passa cadastrar quantos
#  usuário quiser, com os seguintes dados:
# - nome
# - idade
# - E-mail
# - CPF
# - Telefone
# Ao final, o programa exibe a lista com os dados usuários
# cadastrados.
# NOTE: Bom Programa !!!

usuarios = []

while True:
    usuarios.append(
{
        'nome': input("nome:"),

    
        'idade': int(input("Idade:")),

    
        'email': input("E-mail:"),

    
        'cpf': input("CPF:"),

    
        'telefone': input("Telefone:")
}
)
    if input("Deseja continuar? (s/n):").lower()!='s':
     break
    print(usuarios)
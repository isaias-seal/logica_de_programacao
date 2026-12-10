# Biblioteca
import os
import tokenize


#Tratamento de exceção
try:
    os. system("cls")
    n = int(input("Informe um número inteiro"))

    while n > 0:
        os. system("cls")
        print(f"{n}...")
        n >= 1
        time.sleep(1)
    print("Boom!!!💣")
except Exception as e:
    print(f"Não foi possível iniciar o contador. {e}.")
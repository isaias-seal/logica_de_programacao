#TODO axe_01.py
# Crie um programa para os cinema onde usuário informa o nome
# A idade, e os segundos limpa o terminal e exibe uma lista de
# filme, sua respectiva salas e a classificação indicativa.
# O usuário devera escolher a sala do filme desejado, e o programa
# Devera importar a impressão e encerrar. caso o usuário tenha a 
# Idade máxima para ver o filme, senão, o programa deve bloquear
# a entrada do usuário e reexibir o menu que o mesmo possa
# Escolher outro filme. 

# Importa biblioteca
import os 
import time

os.system("cls")

# Coletar dados iniciais do usuário

nome = input("Informe seu nome:").strip()
idade = int(input("Informe sua idade").strip().title())
segundos = int(input("Digite o tempo (em segundos) para carregar o menu:"))
idade_minima = 0
fime = None

os.system("cls")

while True: 
 
 print(f"Bem-vindo ao Cinema:")
 print("Escolho a sala do filme: \n")
 print("Sala 1 - Homem Aranha - livre)")
 print("Sala 2 - Vingadores Doomsday - 14 anos")
 print("Sala 3 - Toy Story - 10)")

 sala = input("Informe a sala desejada").strip()

 os.system("cls")

 match sala:
  case "1": 
    filme= "Homem Aranha:"
    idade_minima = idade
  case "2":
    filme="Vingadores Doomsday:"
    idade_minima = 14
  case "3":
   filme="Toy Story"
   idade_minima = 10
  case _:
   print("Sala inexistente")
   continue
 if idade >= idade_minima:
  print(f"Ingresso para {filme}liberado para {nome}")
 print("Tenha um bom filme;")
  
 
 



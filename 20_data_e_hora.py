from datetime import datetime


agora = datetime.now()
print(f"Data e hora atual: {agora.strftime("%d %m/%Y %H %M: %S")}")
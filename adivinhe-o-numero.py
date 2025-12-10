import random
pontos = 0
pc = random.randint(1,10)
while True:
  jogador = int(input("Qual é o número sorteado?: "))
  if jogador == pc:
    pontos += 1
    print(f"Parabêns, você acertou!!! Você tem {pontos} de pontos!!! ")
    pc = random.randint(1,10)
    continue
  elif jogador > pc:
    print("O valor é menor")
  elif jogador < pc:
    print("O valor é maior")
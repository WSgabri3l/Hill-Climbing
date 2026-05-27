import random

#Lista Numérica para Testes.

randomNumList = []

for n in range(0,30):
   
   number = random.randint(0,100)
   randomNumList.append(number)

print(len(randomNumList))

formattedNumList = ""

for n in randomNumList:
  
    formattedNumList = formattedNumList + str(n) + " "

print(f"Lista numérica: {formattedNumList}")

#Capturar um índice aleatório.
index = random.randrange(len(randomNumList))

#Usá-lo para pegar um número aleatório na lista.
randomNumber = randomNumList[index]

print(f"Posição Inicial: {randomNumber}")

#Comparar os próximos números até encontrar o maior seguinte e parar.
for n in range(index, len(randomNumList)):
   
   if randomNumber < randomNumList[n]:
    
    print(f"Posição Final (Maior número próximo): {randomNumList[n]}")
    break
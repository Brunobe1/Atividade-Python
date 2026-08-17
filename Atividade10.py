#Construir um algoritmo que calcule o fatorial de um número N.
num = int(input("Digite um numero para descobrir seu fotorial: "))
for i in range(num-1, 0, -1):
  print(i)
  num = num * i
print(num)
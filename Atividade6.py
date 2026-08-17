#Faça um algoritmo que leia n valores inteiros e escreva quantos desses valores são negativos.
num = None
total = 0
while num != 0:
  num = float(input("Digite um numero(Digite 0 para parar): "))
  if num < 0:
    total = total + 1
print("O total de numeros negativos foram de: ",total)
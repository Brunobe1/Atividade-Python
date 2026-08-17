#Faça um algoritmo que leia 15 números inteiros e escreva, para cada número lido, se é par ou ímpar.
x = 1
while x < 6:
  n = int(input("Digite um numero: "))
  if n%2 == 0:
    print ("Seu numero é par")
  else:
    print("Seu numero é impar")
  x = x + 1
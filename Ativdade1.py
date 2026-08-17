#Faça um algoritmo que: • leia 20 números inteiros; • escreva os números que são negativos; • escreva a média dos números positivos.
x = 1
soma = 0
while x < 6:
  n = int(input("Digite um numero: "))
  if n < 0:
    print(n)
  else:
    positivo = n
    soma = soma + positivo
  x = x+1
print("Sua soma é",soma)
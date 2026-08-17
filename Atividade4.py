#Faça um algoritmo que calcule e escreva a soma dos números pares e a soma dos números ímpares entre 1 e 100.
num = 0
pares = 0
impares = 0
while num < 100:
  num = num + 1
  if num % 2 == 0:
    pares = pares + num
  if num % 2 != 0:
    impares = impares + num
print("A soma dos numero pares foi: ",pares,"e a soma dos numeros impares foi: ",impares)

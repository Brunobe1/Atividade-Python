#Fazer um algoritmo que calcule e imprima o valor de ex através da série:
num = int(input("Digite um numero: "))
fatorial = 1
soma = 0
x = 0
for i in range(31):
  if i > 0:
    fatorial *= i
  x += (num**i)/(fatorial)
print(x)
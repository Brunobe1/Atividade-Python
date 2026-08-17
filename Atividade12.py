#Faça um algoritmo que calcule e escreva a soma da seguinte série de 100 termos: 1/2 + 1/3 ...
num = 0
for i in range(1, 101, 1):
  num = num + 1/i
print(num)
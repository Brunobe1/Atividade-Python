#Faça um algoritmo que calcule e escreva a soma da seguinte série de 100 termos: 1 + 2 + 3 ..
num = 0
for i in range(0,101,1):
  num = num + i
print(f"A soma de todos os numeros de 0 a 100 é de {num}")
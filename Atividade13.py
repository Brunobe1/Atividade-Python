#Fazer um algoritmo para calcular o valor de S, dado por:
num = int(input("Digite um numero: "))
cima = 1
baixo = num
soma = 0
for i in range(num, 0, -1):
  divisao = cima/baixo
  soma = soma + divisao
  cima = cima+1
  print(cima)
  baixo = i - 1
  print(baixo)

print(f"A sua soma é{ soma}")
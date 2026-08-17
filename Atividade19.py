#Faça um algoritmo que leia n números inteiros e escreva, para cada número lido, os divisores e quantidade de divisores. EXEMPLO: número lido = 12 divisores = 1, 2, 3, 4, 6, 12 quantidade divisores = 6
n = int(input("Digite um numero: "))
divisores = []
total = 0
for i in range (1,n+1,1):
  if n%i == 0:
    divisores.append(i)
    total += 1

print(f"Numero lido: {n}, divisores: {divisores}, quantidade de divisores:{total}")
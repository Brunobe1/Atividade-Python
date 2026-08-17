#Um determinado material radioativo perde metade de sua massa a cada 50 segundos. Dada a sua massa inicial em Kg, faça um algoritmo que determine o tempo necessário para que essa massa se torne menor que 0,5 gramas. Escreva a massa inicial, a massa final e o tempo.
peso = int(input("Digite a massa do material raioativo em kg: "))
pesoinicial = peso
peso = peso*1000
tempo = 0
while peso >= 0.5:
  peso = peso/2
  tempo = tempo+50
print(f"A massa inicial é de {pesoinicial}, a massa final é de {peso}, e o tempo necessario para ela chegar nesse peso foi de {tempo} segundos")
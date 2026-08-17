#Dado um conjunto de valores inteiros positivos, determinar qual o menor e qual o maior valor do conjunto. Um número com valor “0” (zero) indica o fim dos dados e não deve ser considerado.
n = int(input("Digite um numero:"))
primeiro = True

while n != 0:
  if primeiro == True:
    min = n
    max = n
    primeiro = False
  else:
    if n > max != 0:
      max = n
    if n < min != 0:
      min = n
  n = int(input("Digite outro numero "))
print("Seu maior numero foi:", max, "e seu menor numero foi:", min)
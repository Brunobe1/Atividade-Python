#Faça um algoritmo que leia a quantidade de tinta que uma caneta, e enquanto a caneta tiver tinta para escrever, escreva “Enquanto tem tinta a caneta escreve...”. Considere que a cada comando de escrita a caneta gasta 2% da tinta que possui.
tinta = 100
while tinta != 0:
  tinta = tinta - 2
  print(f"Enquanto tem tinta a caneta escreve")
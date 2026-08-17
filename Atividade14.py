#O valor aproximado do número p pode ser calculado usando-se a série: sendo o valor de . Faça um algoritmo que calcule e escreva o valor de p usando os 51 primeiros termos da série.
menos = 0
sinal = 1
for i in range(1, 104, 2):
  num = 1/i**3
  menos += sinal * num
  sinal *= -1

pi = (menos*32) ** (1/3)
print(pi)
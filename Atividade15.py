#Fazer um algoritmo que calcule e escreva a soma dos 20 primeiros termos da série:soma = 0
fatorial = 1
for i in range(20):
  if i > 0:
    fatorial *= i
  x = (100-i)/fatorial
  soma += x
  print(f"Fatorail = {fatorial:.0f}/ x = {x:.4f} / Soma = {soma:.4f}")
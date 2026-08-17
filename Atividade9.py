#.Faça um algoritmo que calcule e imprima os valores de y, onde: , para x variando de 1.0 até 5.0, em intervalos de 0.1 unidades.
x = 1.0
y = 0
while x<= 5.0:
  y = (3+2*x+6*x**2)/(1+9*x+16*x**2)
  print(f"O valor de Y para {x:.2f} é {y}")
  x = x + 0.1

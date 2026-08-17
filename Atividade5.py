#Faça um algoritmo que leia a altura de 20 pessoas e calcule a média aritmética das alturas.
pess = 0
total = 0
while pess < 5:
  alt = float(input("Digite a altura de uma pessoa: "))
  total = total + alt
  pess = pess + 1
media = total/5
print("A media das alturas foi:", media)
#Faça um algoritmo que leia n pares de valores, sendo o primeiro valor o número de inscrição do atleta e o segundo a altura (em cm) do atleta. Escreva: • o número de inscrição e a altura do atleta mais alto; • o número de inscrição e a altura do atleta mais baixo; • a altura média do grupo de atletas.
min = 1000000000
max = 0
insmin = 1000000000
insmax = 0
total = 0
alt = 0
contador = 0
ins = int(input("Digite o numero de inscrição do atleta: \nDigite 0 na inscrição para parar\n"))
while ins != 0:

  alt = int(input("Digite a altura deste atleta em cm: "))
  if alt > max:
    max = alt
    insmax = ins
  if alt < min:
    min = alt
    insmin = ins
  contador = contador + 1
  ins = int(input("Digite o numero de inscrição do atleta: "))
  total = total + alt
media = total/contador
print(f"O maior atleta foi o {insmax}, com uma altura de {max}")
print(f"O menor atleta foi o {insmin}, com uma altura de {min}")
print(f"A media geral de altura dos jogadores foi de {media}")
#Faça um algoritmo que leia valores, sendo que cada valor representa a idade de uma pessoa. Calcule e escreva a idade média do grupo de pessoas. Só devem ser computados no cálculo valores maiores do que zero. O algoritmo deve apresentar ao usuário a seguinte mensagem: deseja digitar mais um valor: s (SIM) / n (NAO)?, antes de prosseguir com a entrada de dados.
idadetotal = 0
medidade = 0
divisor = 0
for i in range(1,1000,1):
  idade = int(input(f"Digite a idade da {i}º pessoa: "))
  if idade > 0:
    idadetotal = idadetotal + idade
    divisor += 1
    medidade = idadetotal / divisor
  else:
    resposta = str(input("Deseja digitar mais um valor: s (SIM) / n (NAO)?"))
    if resposta == "n":
      break
print(f"A media das idades foi de {medidade}")

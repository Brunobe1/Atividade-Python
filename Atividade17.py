#Foi feita uma pesquisa de audiência de canal de TV em n casas de um determinado bairro de Joinville, em um certo dia do mês. Na pesquisa foi utilizado um coletor de dados portátil. Para cada casa visitada, foi fornecido o número do canal (4, 5, 9, 12) e o número de pessoas que estavam assistindo a TV naquele horário, considerando que em cada casa só existia uma televisão. Em casas onde a televisão estava desligada, foi registrado zero para o número do canal e para o número de pessoas. Faça um algoritmo que calcule e escreva, para cada emissora, o percentual de audiência.
cont4 = 0
cont5 = 0
cont9 = 0
cont12 = 0
totalp = 0
n = int(input(f"Digite o numero de casas visitadas: "))
for i in range(1, n+1, 1):
  canal = int(input(f"Digite o canal que a casa {i} estava assisndo: "))
  if canal == 4 or canal == 5 or canal == 9 or canal == 12:
    pessoas = int(input("Quantas pessoas estavam assistindo este canal: "))
    totalp = totalp+pessoas
    if canal == 4:
      cont4 = cont4+pessoas
    elif canal == 5:
      cont5 = cont5+pessoas
    elif canal == 9:
      cont9 = cont9+pessoas
    elif canal == 12:
      cont12 = cont12+pessoas
print("-----------------------------------------------------------------------")
print(f"O percentual de audiencia da emissora 4 foi de: {(cont4/totalp)*100}%")
print(f"O percentual de audiencia da emissora 5 foi de: {(cont5/totalp)*100}%")
print(f"O percentual de audiencia da emissora 9 foi de: {(cont9/totalp)*100}%")
print(f"O percentual de audiencia da emissora 12 foi de: {(cont12/totalp)*100}%")
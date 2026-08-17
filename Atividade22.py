#Faça um algoritmo que: • leia, para n pessoas, a altura e o sexo (sexo = 'M' ou sexo = 'm' para masculino e sexo = 'F' ou sexo = 'f' para feminino); • escreva a média da altura das mulheres; • escreva a média da altura da turma.
n = int(input("Quantas pessoas voce ira escrever: "))
mulheres = 0
altmulher = 0
medmulher = 0
alttotal = 0
medtotal = 0
for i in range(1,n+1,1):
  sexo = str(input(f"Digite o sexo da {i}º pessoa(M para masculino e F para feminino): "))
  altura = int(input(f"Digite a altura da {i}º pessoa em cm: "))
  if sexo == "f" or sexo == "F":
    mulheres += 1
    altmulher = altmulher + altura
  alttotal = alttotal+altura
medtotal = alttotal / n
medmulher = altmulher / mulheres
print(f"A media das altura das mulheres foi de {medmulher}")
print(f"A media total das alturas foi de {medtotal}")
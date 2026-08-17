#Uma turma tem 50 alunos. Faça um algoritmo que: • leia para cada aluno o seu nome e idade; • escreva os nomes dos alunos que tem 18 anos; • escreva a quantidade de alunos que tem idade acima de 20 anos.
alunos = []
total = 0
for i in range(1, 11, 1):
  nome = str(input(f"Digite o nome do {i}º aluno: "))
  idade = int(input(f"Digite a idade deste aluno: "))
  if idade == 18:
    alunos.append(nome)
  if idade > 20:
    total += 1
print(f"Os alunos que tem 18 anos são:{alunos}, e {total} alunos tem mais de 18 anos")
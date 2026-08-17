#Os regulamentos de uma competição de pesca impõem um limite no peso total de pesca de um dia. Faça um algoritmo que leia o limite diário (em quilogramas) e então leia o peso (em gramas) de cada peixe e escreva o peso total da pesca obtido até aquele ponto. Quando o limite diário for excedido escreva uma mensagem e encerre a execução do algoritmo. O algoritmo deve ainda apresentar ao usuário a seguinte mensagem: informar o peso de mais um peixe: s (SIM) / n (NÃO)? antes de prosseguir com a entrada de dados.
limite = float(input("Digite o limite diário de pesca (kg): "))
total_gramas = 0
continuar = "s"
while continuar == "s":
    peso = float(input("Digite o peso do peixe (g): "))
    total_gramas += peso
    total_kg = total_gramas / 1000
    print("Peso total da pesca:", round(total_kg, 2), "kg")
    if total_kg > limite:
        print("Limite diário excedido!")
        break
    continuar = input(f"Informar o peso de mais um peixe: s (SIM) / n (NÃO)? ").lower()

print("Programa encerrado.")
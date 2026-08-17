#Foi feita uma pesquisa do consumo mensal de energia elétrica em uma determinada cidade. Para cada consumidor, são fornecidos os seguintes dados: número de identificação do consumidor, quantidade de kWh consumidos durante o mês, código do tipo de consumidor (R - residencial, C - comercial, I - industrial). Faça um algoritmo que: a) leia o preço do kWh por tipo de consumidor; b) leia os dados de n consumidores; c) escreva o número de identificação e o total a pagar, para cada consumidor; d) escreva a quantidade total de KWh consumida para cada um dos três tipos de consumidores; e) escreva a quantidade média geral de consumo.
precor = float(input("Preço do kWh residencial: "))
precoc = float(input("Preço do kWh comercial: "))
precoi = float(input("Preço do kWh industrial: "))
n = int(input("Digite a quantidade de consumidores: "))

totalr = 0
totalc = 0
totali = 0
totalgeral = 0

for i in range(n):
    print(f"\nConsumidor {i + 1}")

    identificacao = input("Número de identificação: ")
    consumo = float(input("Quantidade de kWh consumidos: "))
    tipo = input("Tipo de consumidor (R/C/I): ").upper()

    if tipo == "R":
        totalpagar = consumo * precor
        totalr += consumo

    elif tipo == "C":
        totalpagar = consumo * precoc
        totalc += consumo

    elif tipo == "I":
        totalpagar = consumo * precoi
        totali += consumo

    else:
        print("Tipo inválido!")
        continue

    totalgeral += consumo

    print(f"\nIdentificação:{identificacao}")
    print(f"Total a pagar: R${totalpagar}")

media = totalgeral / n

print(f"\nTotal consumido por tipo:")
print(f"Residencial: {totalr}, kWh")
print(f"Comercial: {totalc}, kWh")
print(f"Industrial: {totali}, kWh")

print(f"Média geral de consumo: {media} kWh")
#Um motorista acaba de voltar de um feriado prolongado. Antes de sair de viagem e imediatamente após retornar, o motorista encheu o tanque do veículo e registrou as medidas do odômetro. Em cada parada feita durante a viagem, foi registrado o valor do odômetro e a quantidade de combustível comprado para reabastecer o veículo (suponha que o tanque ficou vazio e foi enchido a cada parada). Faça um algoritmo que leia o número total de reabastecimentos feitos (incluindo o primeiro) e os dados registrados relativos à compra de combustível. Calcule e escreva: a) a quilometragem obtida por litro de combustível entre cada par de paradas b) a quilometragem média obtida por litro de combustível em toda a viagem.
n = int(input("Digite o número total de abastecimentos: "))
kmtotal = 0
litrostotal = 0
odometroanterior = float(input("Odômetro no primeiro abastecimento: "))
litros = float(input("Litros abastecidos: "))
litrostotal += litros
for i in range(2, n + 1):
    print(f"\nAbastecimento {i}")
    odometroatual = float(input("Odômetro: "))
    litros = float(input("Litros abastecidos: "))
    distancia = odometroatual - odometroanterior
    consumo = distancia / litros
    print(f"Quilometragem por litro:{consumo} km/l")
    kmtotal += distancia
    litrostotal += litros
    odometro_anterior = odometro_atual
media = kmtotal / litrostotal

print(f"\nQuilometragem média da viagem:{media} km/l")
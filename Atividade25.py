#Um hotel cobra R 50,00dediáriaporhóspedeemaisumataxadeserviços.Ataxadeserviçoséde:∙R  7,50 por diária, caso o número de diárias seja menor que 15; • R 6,50pordiária,casoonúmerodediáriassejaiguala15;∙R  5,00 por diária, caso o número de diárias seja maior que 15.Faça um algoritmo que apresente as seguintes opções ao recepcionista:encerrar a conta de um hóspede verificar número de contas encerradas finalizar a execução Caso a opção escolhida seja a primeira, leia o nome e o número de diárias do hóspede e escreva o nome e total a ser pago. Caso a opção escolhida seja a segunda, informe o número de hóspedes que deixaram o hotel (número de contas encerradas).
contas_encerradas = 0
while True:
    print("\n1 - Encerrar conta de um hóspede")
    print("2 - Verificar número de contas encerradas")
    print("3 - Finalizar execução")
    opcao = int(input("Escolha uma opção: "))
    if opcao == 1:
        nome = input("Digite o nome do hóspede: ")
        diarias = int(input("Digite o número de diárias: "))
        valor_diaria = 50
        # Taxa de serviço
        if diarias < 15:
            taxa = 7.50
        elif diarias == 15:
            taxa = 6.50
        else:
            taxa = 5.00
        total = (valor_diaria + taxa) * diarias
        print(f"\nHóspede: {nome}")
        print(f"Valor total a pagar: R$ {total:.2f}")
        contas_encerradas += 1
    elif opcao == 2:
        print(f"\nNúmero de contas encerradas: {contas_encerradas}")
    elif opcao == 3:
        print("\nPrograma finalizado.")
        break
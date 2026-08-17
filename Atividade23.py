#Uma loja de departamentos oferece para seus clientes um determinado desconto de acordo com o valor da compra efetuada. O desconto é de 20% caso o valor da compra seja maior que R$ 500,00 e de 15% caso seja menor ou igual. Faça um algoritmo que leia, para cada cliente, nome, endereço e valor da compra e escreva o total a pagar. Um nome de cliente igual a ULTIMO indica o fim da entrada de dados.
ultimonome = ""
while True:
    nome = input("Digite o seu nome: ")
    if nome == ultimonome:
        break
    endereco = input("Digite seu endereço: ")
    valorinicial = float(input("Digite o valor da compra: "))
    if valorinicial > 500:
        valorfinal = valorinicial * 0.8
    else:
        valorfinal = valorinicial * 0.75
    print(f"Cliente {nome}, endereço {endereco}, valor a pagar {valorfinal}")
    ultimonome = nome
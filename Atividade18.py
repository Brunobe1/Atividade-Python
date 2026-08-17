#Uma companhia de teatro planeja dar uma série de espetáculos. A direção calcula que, a R 5,00oingresso,serãovendidos120ingressos.ComadiminuiçãodeR  0,50 no preço dos ingressos, espera-se que haja um aumento de 26 ingressos vendidos. As despesas estão estipuladas em R 200,00independentedonúmerodeingressosvendidos.Façaumalgoritmoqueescrevaumatabelacontendoopreçodoingresso,onúmerodeingressoseolucroesperadoemfunçãodopreçodoingresso,fazendo−sevariarestepreçodeR  5,00 a R 1,00deR  0,50 em R$ 0,50. Escreva também o lucro máximo esperado, o preço e o número de ingressos correspondentes.preco = 5.0
ingressos = 120
despesas = 200
maior_lucro = 0
melhor_preco = 0
melhor_ingressos = 0

print("Preço\tIngressos\tLucro")

while preco >= 1.0:
    lucro = (preco * ingressos) - despesas

    print(f"R$ {preco:.2f}\t{ingressos}\t\tR$ {lucro:.2f}")

    if lucro > maior_lucro:
        maior_lucro = lucro
        melhor_preco = preco
        melhor_ingressos = ingressos

    preco -= 0.5
    ingressos += 26

# Resultado final
print("\nLucro máximo esperado:")
print(f"Lucro: R$ {maior_lucro:.2f}")
print(f"Preço do ingresso: R$ {melhor_preco:.2f}")
print(f"Número de ingressos: {melhor_ingressos}")
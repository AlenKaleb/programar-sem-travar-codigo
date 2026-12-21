# Exercício 6.2: cace o defeito.
# A função devolve o maior número de uma lista. Funciona para
# maior([3, 9, 4]), mas erra em outros casos. Descubra quais com
# experimentos, explique a causa e conserte.


def maior(valores):
    resposta = 0
    for valor in valores:
        if valor > resposta:
            resposta = valor
    return resposta

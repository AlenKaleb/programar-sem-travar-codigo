# Exercício 8.1: contar repetições (solução).


def contar(palavras):
    contagem = {}
    for palavra in palavras:
        contagem[palavra] = contagem.get(palavra, 0) + 1
    return contagem

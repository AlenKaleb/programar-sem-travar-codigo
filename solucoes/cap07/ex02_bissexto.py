# Exercício 7.2: os testes vêm primeiro (solução).


def eh_bissexto(ano):
    if ano % 400 == 0:
        return True
    if ano % 100 == 0:
        return False
    return ano % 4 == 0

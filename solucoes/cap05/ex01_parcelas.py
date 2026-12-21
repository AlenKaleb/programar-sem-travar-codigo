# Exercício 5.1: dividir em parcelas (solução).
# Passos: dividir sem sobra; ver quanto sobrou; dar 1 centavo a mais
# para cada uma das primeiras parcelas, até acabar a sobra.


def parcelas(total, quantas):
    base = total // quantas
    sobra = total % quantas
    lista = []
    for numero in range(quantas):
        if numero < sobra:
            lista.append(base + 1)
        else:
            lista.append(base)
    return lista

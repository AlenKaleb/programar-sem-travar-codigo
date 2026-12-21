# Exercício 9.1: revise o código que a IA entregou (solução).
# Caso de borda que falha: ultimos([1, 2, 3], 0) devolve a lista
# inteira, porque -0 é 0 e lista[0:] é tudo.


def ultimos(lista, n):
    if n <= 0:
        return []
    return lista[-n:]

# Exercício 9.1: revise o código que a IA entregou.
# Pediram a uma IA "uma função que devolve os n últimos itens de uma
# lista" e ela respondeu com o código abaixo. Ele parece certo e
# funciona em ultimos([1, 2, 3, 4], 2), que devolve [3, 4].
# Antes de confiar: escreva no papel três casos de borda (lista
# vazia, n maior que a lista, n igual a zero), preveja a resposta,
# rode e conserte o que estiver errado.


def ultimos(lista, n):
    return lista[-n:]

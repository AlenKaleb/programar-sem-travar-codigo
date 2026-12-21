# Exercício 6.1: cace o defeito.
# A função deveria somar os números de 1 até n: soma_ate(4) é
# 1 + 2 + 3 + 4 = 10. Ela não dá erro, mas a resposta sai errada.
# Use o método do capítulo: hipótese, experimento, conclusão.
# Anote a hipótese antes de mudar qualquer coisa.


def soma_ate(n):
    soma = 0
    for numero in range(1, n):
        soma = soma + numero
    return soma

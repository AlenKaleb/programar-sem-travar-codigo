# Exercício 6.1: cace o defeito (solução).
# Hipótese: o range para antes do n.
# Experimento: print(list(range(1, 4))) mostra [1, 2, 3].
# Conclusão: o fim do range não entra; use n + 1.


def soma_ate(n):
    soma = 0
    for numero in range(1, n + 1):
        soma = soma + numero
    return soma

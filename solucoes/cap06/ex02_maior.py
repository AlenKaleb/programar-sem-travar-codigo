# Exercício 6.2: cace o defeito (solução).
# Experimento: maior([-5, -2]) devolve 0, que nem está na lista.
# Causa: começar com 0 supõe que algum valor é positivo.
# Conserto: começar com o primeiro valor da lista.


def maior(valores):
    resposta = valores[0]
    for valor in valores:
        if valor > resposta:
            resposta = valor
    return resposta

# Exercício 7.1: escreva os testes (solução).


def testar(desconto):
    assert desconto(1000, "DEZ") == 900
    assert desconto(999, "DEZ") == 900   # 99,9 de desconto vira 99
    assert desconto(1000, "FRETE") == 1000
    assert desconto(1000, "QUALQUER") == 1000
    assert desconto(0, "DEZ") == 0

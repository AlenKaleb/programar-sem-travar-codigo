# Exercício 7.1: escreva os testes.
# A função desconto(preco, cupom) recebe um preço em centavos e um
# cupom e devolve o preço com desconto, também em centavos:
#   - cupom "DEZ" tira 10% do preço; a fração de centavo do desconto
#     é cortada, nunca arredondada;
#   - cupom "FRETE" não muda o preço;
#   - qualquer outro cupom não muda o preço;
# Escreva dentro de testar() os asserts que conferem essas regras.
# O verificador roda os seus testes contra a função certa (eles têm
# de passar) e contra três versões com defeito (eles têm de falhar
# em todas). Se alguma versão com defeito passar, falta um teste.


def testar(desconto):
    assert desconto(1000, "DEZ") == 900
    # Seus asserts abaixo desta linha.

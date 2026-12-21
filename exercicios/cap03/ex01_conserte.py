# Exercício 3.1: conserte o programa.
# Este programa tem três erros. Rode, leia a mensagem de baixo para
# cima, conserte UM erro e rode de novo. Repita até ele mostrar:
#   Total do lanche: R$ 23,40
# Anote, para cada erro, o tipo e a linha que a mensagem apontou.
salgado = 870
suco = 650
cafe = 820

total = salgado + suco + cafe
reais = totl // 100
resto = total % 100
print("Total do lanche: R$ " + reais + "," + str(resto)

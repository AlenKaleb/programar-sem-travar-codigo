# Exercício 3.1: conserte o programa (solução).
salgado = 870
suco = 650
cafe = 820

total = salgado + suco + cafe
reais = total // 100
resto = total % 100
print("Total do lanche: R$ " + str(reais) + "," + str(resto))

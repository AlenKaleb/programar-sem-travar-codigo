# Cofrinho, capítulo 4: anota vários gastos e avisa perto do limite.
limite = 50000  # R$ 500,00 em centavos
total = 0
quantidade = 0

while True:
    descricao = input("Com o que você gastou? (Enter para sair) ")
    if descricao == "":
        break

    valor_texto = input("Quanto custou (ex.: 12,50)? ")
    try:
        valor = float(valor_texto.replace(",", "."))
    except ValueError:
        print(f'"{valor_texto}" não é um valor. Use algo como 12,50.')
        continue

    centavos = round(valor * 100)
    total = total + centavos
    quantidade = quantidade + 1

    if total > limite:
        print("Atenção: você passou do limite do mês.")
    elif total * 100 >= limite * 80:
        print("Cuidado: você já usou 80% do limite.")

reais = total // 100
resto = total % 100
print(f"{quantidade} gastos anotados. Total: R$ {reais},{resto:02d}")

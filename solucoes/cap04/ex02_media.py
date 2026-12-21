# Exercício 4.2: média das notas (solução).
soma = 0
quantidade = 0
while True:
    texto = input("Nota (Enter para terminar): ")
    if texto == "":
        break
    soma = soma + float(texto.replace(",", "."))
    quantidade = quantidade + 1

if quantidade == 0:
    print("Nenhuma nota.")
else:
    print(f"Média: {soma / quantidade:.1f}")

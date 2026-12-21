# Cofrinho, capítulo 2: lê um gasto do teclado e guarda em centavos.
descricao = input("Com o que você gastou? ")
valor_texto = input("Quanto custou (ex.: 12.50)? ")

valor = float(valor_texto)
centavos = round(valor * 100)

reais = centavos // 100
resto = centavos % 100
print(f"Anotado: {descricao}, R$ {reais},{resto:02d}")

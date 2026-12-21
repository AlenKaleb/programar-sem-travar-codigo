# Cofrinho, capítulo 3: aceita vírgula e explica o valor que não serve.
descricao = input("Com o que você gastou? ")
valor_texto = input("Quanto custou (ex.: 12,50)? ")

try:
    valor = float(valor_texto.replace(",", "."))
except ValueError:
    print(f'"{valor_texto}" não é um valor. Use algo como 12,50.')
else:
    centavos = round(valor * 100)
    reais = centavos // 100
    resto = centavos % 100
    print(f"Anotado: {descricao}, R$ {reais},{resto:02d}")

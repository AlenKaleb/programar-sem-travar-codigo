# Exercício 2.3: de centavos para reais (solução).
centavos = int(input("Centavos: "))
reais = centavos // 100
resto = centavos % 100
print(f"R$ {reais},{resto:02d}")

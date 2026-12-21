# Exercício 3.2: entrada que não é número (solução).
idade_texto = input("Quantos anos você tem? ")

try:
    idade = int(idade_texto)
except ValueError:
    print("Digite só números, como 25.")
else:
    print(f"Ano que vem você terá {idade + 1} anos.")

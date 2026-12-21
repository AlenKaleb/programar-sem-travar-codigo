# Cofrinho, capítulo 7: funções conferidas por testes automáticos.
import math

LIMITE = 50000  # R$ 500,00 em centavos


def ler_centavos(texto):
    """Converte '12,50', '12.50', '1.000,50' ou 'R$ 12,50' em centavos.

    Devolve None se o texto não for um valor positivo.
    """
    texto = texto.strip().removeprefix("R$").strip()
    if "," in texto:
        texto = texto.replace(".", "").replace(",", ".")
    try:
        valor = float(texto)
    except ValueError:
        return None
    if not math.isfinite(valor) or valor <= 0:
        return None
    return round(valor * 100)


def formatar_reais(centavos):
    """Converte 1250 em 'R$ 12,50'."""
    reais = centavos // 100
    resto = centavos % 100
    return f"R$ {reais},{resto:02d}"


def situacao_do_limite(total, limite):
    """Diz se o total passou do limite, está perto (80%) ou tranquilo."""
    if total > limite:
        return "passou"
    usado = total * 100 // limite
    if usado >= 80:
        return "perto"
    return "ok"


def main():
    total = 0
    quantidade = 0
    while True:
        descricao = input("Com o que você gastou? (Enter para sair) ")
        if descricao == "":
            break
        texto = input("Quanto custou (ex.: 12,50)? ")
        centavos = ler_centavos(texto)
        if centavos is None:
            print(f'"{texto}" não é um valor. Use algo como 12,50.')
            continue
        total = total + centavos
        quantidade = quantidade + 1
        situacao = situacao_do_limite(total, LIMITE)
        if situacao == "passou":
            print("Atenção: você passou do limite do mês.")
        elif situacao == "perto":
            print("Cuidado: você já usou 80% do limite.")
    total_texto = formatar_reais(total)
    print(f"{quantidade} gastos anotados. Total: {total_texto}")


if __name__ == "__main__":
    main()

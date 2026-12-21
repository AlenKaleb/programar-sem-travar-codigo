# Cofrinho, capítulo 12: o programa completo, com menu.
import csv
import math
import os
from datetime import date

LIMITE = 50000  # R$ 500,00 em centavos
ARQUIVO = "gastos.csv"
CAMPOS = ["data", "descricao", "categoria", "valor"]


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


def carregar_gastos(caminho):
    """Lê o CSV e devolve uma lista de gastos (dicionários)."""
    gastos = []
    if not os.path.exists(caminho):
        return gastos
    with open(caminho, encoding="utf-8", newline="") as arquivo:
        leitor = csv.DictReader(arquivo, delimiter=";")
        for numero, linha in enumerate(leitor, start=2):
            centavos = ler_centavos(linha["valor"])
            if centavos is None:
                print("Linha", numero, "ignorada: valor", linha["valor"])
                continue
            gastos.append({
                "data": linha["data"],
                "descricao": linha["descricao"],
                "categoria": linha["categoria"],
                "centavos": centavos,
            })
    return gastos


def salvar_gasto(caminho, gasto):
    """Acrescenta um gasto no fim do CSV, com cabeçalho se for novo."""
    novo = not os.path.exists(caminho) or os.path.getsize(caminho) == 0
    with open(caminho, "a", encoding="utf-8", newline="") as arquivo:
        escritor = csv.writer(arquivo, delimiter=";")
        if novo:
            escritor.writerow(CAMPOS)
        valor = formatar_reais(gasto["centavos"]).removeprefix("R$ ")
        escritor.writerow([gasto["data"], gasto["descricao"],
                           gasto["categoria"], valor])


def total_por_categoria(gastos):
    """Soma os centavos de cada categoria: {'Mercado': 38750, ...}."""
    totais = {}
    for gasto in gastos:
        categoria = gasto["categoria"]
        totais[categoria] = totais.get(categoria, 0) + gasto["centavos"]
    return totais


def total_geral(gastos):
    """Soma os centavos de todos os gastos."""
    total = 0
    for gasto in gastos:
        total = total + gasto["centavos"]
    return total


def centavos_do(gasto):
    """Diz por qual valor ordenar um gasto."""
    return gasto["centavos"]


def maiores_gastos(gastos, quantos=3):
    """Devolve os gastos de maior valor, do maior para o menor."""
    ordenados = sorted(gastos, key=centavos_do, reverse=True)
    return ordenados[:quantos]


def mostrar_maiores(gastos):
    print("Maiores gastos:")
    for gasto in maiores_gastos(gastos):
        valor = formatar_reais(gasto["centavos"])
        print(f"  {gasto['descricao']} ({gasto['categoria']}): {valor}")


def gastos_do_mes(gastos, ano, mes):
    """Filtra os gastos de um mês. A data vem no formato 2026-12-05."""
    do_mes = []
    for gasto in gastos:
        dia = date.fromisoformat(gasto["data"])
        if dia.year == ano and dia.month == mes:
            do_mes.append(gasto)
    return do_mes


def valor_do_par(par):
    """Num par (categoria, centavos), devolve os centavos."""
    return par[1]


def relatorio_do_mes(gastos, ano, mes):
    """Monta o texto do relatório: categorias da maior para a menor."""
    do_mes = gastos_do_mes(gastos, ano, mes)
    total = total_geral(do_mes)
    linhas = [f"Relatório de {mes:02d}/{ano}"]
    if total == 0:
        linhas.append("  Nenhum gasto neste mês.")
        return "\n".join(linhas)
    totais = total_por_categoria(do_mes)
    pares = sorted(totais.items(), key=valor_do_par, reverse=True)
    for categoria, centavos in pares:
        parte = centavos * 100 // total
        valor = formatar_reais(centavos)
        linhas.append(f"  {categoria}: {valor} ({parte}%)")
    linhas.append(f"  Total: {formatar_reais(total)}")
    return "\n".join(linhas)


def mostrar_totais(gastos):
    for categoria, centavos in total_por_categoria(gastos).items():
        print(f"  {categoria}: {formatar_reais(centavos)}")
    print(f"  Total: {formatar_reais(total_geral(gastos))}")


def anotar(gastos):
    """Pergunta um gasto, salva no arquivo e devolve False ao sair."""
    descricao = input("Com o que você gastou? (Enter para sair) ")
    if descricao == "":
        return False
    categoria = input("Categoria (ex.: Mercado, Transporte)? ")
    texto = input("Quanto custou (ex.: 12,50)? ")
    centavos = ler_centavos(texto)
    if centavos is None:
        print(f'"{texto}" não é um valor. Use algo como 12,50.')
        return True
    gasto = {"data": date.today().isoformat(), "descricao": descricao,
             "categoria": categoria, "centavos": centavos}
    salvar_gasto(ARQUIVO, gasto)
    gastos.append(gasto)
    hoje = date.today()
    do_mes = gastos_do_mes(gastos, hoje.year, hoje.month)
    situacao = situacao_do_limite(total_geral(do_mes), LIMITE)
    if situacao == "passou":
        print("Atenção: você passou do limite do mês.")
    elif situacao == "perto":
        print("Cuidado: você já usou 80% do limite.")
    return True


MENU = """
1. Anotar gastos
2. Relatório do mês
3. Maiores gastos
0. Sair"""


def main():
    gastos = carregar_gastos(ARQUIVO)
    print(f"Cofrinho: {len(gastos)} gastos no arquivo.")
    while True:
        print(MENU)
        opcao = input("Escolha: ").strip()
        if opcao == "1":
            while anotar(gastos):
                pass
        elif opcao == "2":
            hoje = date.today()
            print(relatorio_do_mes(gastos, hoje.year, hoje.month))
        elif opcao == "3":
            mostrar_maiores(gastos)
        elif opcao == "0":
            print("Até a próxima.")
            break
        else:
            print(f'Opção "{opcao}" não existe. Use 1, 2, 3 ou 0.')


if __name__ == "__main__":
    main()

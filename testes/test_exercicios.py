"""Verificador dos exercícios. Rode com: python verificar.py <capítulo>."""
import importlib.util

import pytest

from conftest import rodar


def ultima_linha(saida: str) -> str:
    linhas = [l for l in saida.strip().splitlines() if l.strip()]
    if not linhas:
        return ""
    # input() escreve a pergunta sem pular linha: fica só o que vem depois do último "? " ou ": ".
    return linhas[-1].strip()


def termina_com(saida: str, esperado: str) -> bool:
    return ultima_linha(saida).endswith(esperado)


# ------------------------------------------------------------------ capítulo 1
def test_cap01_ex01_semana(exercicio):
    r = rodar(exercicio(1, "ex01_semana.py"))
    assert r.returncode == 0, r.stderr
    assert ultima_linha(r.stdout) == "Total da semana: 120"


def test_cap01_ex02_pizza(exercicio):
    r = rodar(exercicio(1, "ex02_pizza.py"))
    assert r.returncode == 0, r.stderr
    assert ultima_linha(r.stdout) == "Cada um paga: 25.25"


# ------------------------------------------------------------------ capítulo 2
def carregar(caminho):
    spec = importlib.util.spec_from_file_location("previsoes", caminho)
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo


@pytest.mark.parametrize("trecho,esperado", [(1, "3"), (2, "42"), (3, "12 5"), (4, "30")])
def test_cap02_ex01_preveja(exercicio, trecho, esperado):
    previsoes = carregar(exercicio(2, "ex01_preveja.py"))
    escrito = str(getattr(previsoes, f"previsao_{trecho}")).strip()
    assert escrito, f"Trecho {trecho}: escreva sua previsão entre as aspas."
    assert escrito == esperado, (f"Trecho {trecho}: você previu {escrito!r}. Rode o trecho, "
                                 "compare com a sua tabela de estado e ache a linha em que ela errou.")


@pytest.mark.parametrize("digitado,esperado", [("7.35", "735 centavos"), ("0.1", "10 centavos"),
                                              ("19.99", "1999 centavos")])
def test_cap02_ex02_centavos(exercicio, digitado, esperado):
    r = rodar(exercicio(2, "ex02_centavos.py"), digitado + "\n")
    assert r.returncode == 0, r.stderr
    assert termina_com(r.stdout, esperado)


@pytest.mark.parametrize("digitado,esperado", [("1205", "R$ 12,05"), ("990", "R$ 9,90"), ("7", "R$ 0,07")])
def test_cap02_ex03_real(exercicio, digitado, esperado):
    r = rodar(exercicio(2, "ex03_real.py"), digitado + "\n")
    assert r.returncode == 0, r.stderr
    assert termina_com(r.stdout, esperado)


# ------------------------------------------------------------------ capítulo 3
def test_cap03_ex01_conserte(exercicio):
    r = rodar(exercicio(3, "ex01_conserte.py"))
    assert r.returncode == 0, "Ainda há erro. Leia a última linha:\n" + r.stderr
    assert ultima_linha(r.stdout) == "Total do lanche: R$ 23,40"


@pytest.mark.parametrize("digitado,esperado", [("25", "Ano que vem você terá 26 anos."),
                                              ("vinte", "Digite só números, como 25."),
                                              ("", "Digite só números, como 25.")])
def test_cap03_ex02_idade(exercicio, digitado, esperado):
    r = rodar(exercicio(3, "ex02_idade.py"), digitado + "\n")
    assert "Traceback" not in r.stderr, "O programa terminou com erro:\n" + r.stderr
    assert termina_com(r.stdout, esperado)


# ------------------------------------------------------------------ capítulo 4
from conftest import importar  # noqa: E402


def test_cap04_ex01_tabuada(exercicio):
    r = rodar(exercicio(4, "ex01_tabuada.py"), "7\n")
    assert r.returncode == 0, r.stderr
    for n in range(1, 11):
        assert f"7 x {n} = {7 * n}" in r.stdout, f"Falta a linha: 7 x {n} = {7 * n}"


@pytest.mark.parametrize("digitado,esperado", [("7\n8,5\n8\n\n", "Média: 7.8"),
                                              ("10\n\n", "Média: 10.0"),
                                              ("\n", "Nenhuma nota.")])
def test_cap04_ex02_media(exercicio, digitado, esperado):
    r = rodar(exercicio(4, "ex02_media.py"), digitado)
    assert r.returncode == 0, r.stderr
    assert termina_com(r.stdout, esperado)


# ------------------------------------------------------------------ capítulo 5
@pytest.mark.parametrize("total,quantas,esperado", [(10000, 3, [3334, 3333, 3333]),
                                                   (900, 3, [300, 300, 300]),
                                                   (1001, 4, [251, 250, 250, 250]),
                                                   (5, 1, [5])])
def test_cap05_ex01_parcelas(exercicio, total, quantas, esperado):
    modulo = importar(exercicio(5, "ex01_parcelas.py"))
    assert modulo.parcelas(total, quantas) == esperado


@pytest.mark.parametrize("nome,esperado", [("ana maria silva", "AMS"), ("João da Costa", "JC"),
                                          ("Bia", "B"), ("maria das dores dos santos", "MDS")])
def test_cap05_ex02_iniciais(exercicio, nome, esperado):
    assert importar(exercicio(5, "ex02_iniciais.py")).iniciais(nome) == esperado


# ------------------------------------------------------------------ capítulo 6
@pytest.mark.parametrize("n,esperado", [(4, 10), (1, 1), (10, 55), (0, 0)])
def test_cap06_ex01_soma_ate(exercicio, n, esperado):
    assert importar(exercicio(6, "ex01_soma_ate.py")).soma_ate(n) == esperado


@pytest.mark.parametrize("valores,esperado", [([3, 9, 4], 9), ([-5, -2], -2), ([7], 7), ([0, -1], 0)])
def test_cap06_ex02_maior(exercicio, valores, esperado):
    assert importar(exercicio(6, "ex02_maior.py")).maior(valores) == esperado


# ------------------------------------------------------------------ capítulo 7
def desconto_certo(preco, cupom):
    if cupom == "DEZ":
        return preco - preco * 10 // 100
    return preco


def desconto_fixo(preco, cupom):          # tira sempre 100 centavos
    return preco - 100 if cupom == "DEZ" else preco


def desconto_para_todos(preco, cupom):    # qualquer cupom dá desconto
    return preco - preco * 10 // 100


def desconto_arredondado(preco, cupom):   # arredonda em vez de cortar
    return preco - round(preco * 0.1) if cupom == "DEZ" else preco


def test_cap07_ex01_seus_testes_passam_na_funcao_certa(exercicio):
    importar(exercicio(7, "ex01_seus_testes.py")).testar(desconto_certo)


@pytest.mark.parametrize("defeituosa", [desconto_fixo, desconto_para_todos, desconto_arredondado],
                         ids=["desconto fixo de 100", "cupom qualquer", "arredondamento"])
def test_cap07_ex01_seus_testes_pegam_o_defeito(exercicio, defeituosa):
    testar = importar(exercicio(7, "ex01_seus_testes.py")).testar
    with pytest.raises(AssertionError):
        testar(defeituosa)


@pytest.mark.parametrize("ano,esperado", [(2024, True), (2023, False), (1900, False), (2000, True),
                                         (2100, False), (1996, True)])
def test_cap07_ex02_bissexto(exercicio, ano, esperado):
    assert importar(exercicio(7, "ex02_bissexto.py")).eh_bissexto(ano) is esperado


# ------------------------------------------------------------------ capítulo 8
def test_cap08_ex01_contar(exercicio):
    contar = importar(exercicio(8, "ex01_contar.py")).contar
    assert contar(["pão", "leite", "pão"]) == {"pão": 2, "leite": 1}
    assert contar([]) == {}


def test_cap08_ex02_notas_csv(exercicio, tmp_path):
    arquivo = tmp_path / "notas.csv"
    arquivo.write_text("aluno;nota\nAna;8,5\nBruno;6\nAna;9,5\n", encoding="utf-8")
    medias = importar(exercicio(8, "ex02_notas_csv.py")).medias(arquivo)
    assert medias == {"Ana": 9.0, "Bruno": 6.0}


# ------------------------------------------------------------------ capítulo 9
@pytest.mark.parametrize("lista,n,esperado", [([1, 2, 3, 4], 2, [3, 4]), ([], 2, []),
                                             ([1, 2], 5, [1, 2]), ([1, 2, 3], 0, [])])
def test_cap09_ex01_revise_a_ia(exercicio, lista, n, esperado):
    assert importar(exercicio(9, "ex01_revise_a_ia.py")).ultimos(lista, n) == esperado


# ------------------------------------------------------------------ capítulo 11
def test_cap11_ex01_dias_ate(exercicio):
    from datetime import date
    dias_ate = importar(exercicio(11, "ex01_dias_ate.py")).dias_ate
    assert dias_ate("2026-12-25", date(2026, 12, 19)) == 6
    assert dias_ate("2026-12-01", date(2026, 12, 19)) == -18
    assert dias_ate("2027-01-01", date(2026, 12, 31)) == 1


def test_cap11_ex02_mais_comum(exercicio):
    mais_comum = importar(exercicio(11, "ex02_mais_comum.py")).mais_comum
    assert mais_comum(["Mercado", "Lazer", "Mercado"]) == "Mercado"
    assert mais_comum([]) is None

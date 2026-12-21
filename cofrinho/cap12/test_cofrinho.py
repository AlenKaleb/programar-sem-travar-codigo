# Testes do Cofrinho, capítulo 12. Rode nesta pasta: python -m pytest
from cofrinho import (carregar_gastos, formatar_reais, ler_centavos,
                      gastos_do_mes, maiores_gastos, relatorio_do_mes,
                      salvar_gasto, situacao_do_limite, total_geral,
                      total_por_categoria)

GASTOS = [
    {"data": "2026-12-01", "descricao": "Feira",
     "categoria": "Mercado", "centavos": 8750},
    {"data": "2026-12-01", "descricao": "Ônibus",
     "categoria": "Transporte", "centavos": 450},
    {"data": "2026-12-03", "descricao": "Supermercado",
     "categoria": "Mercado", "centavos": 21430},
]


def test_funcoes_do_capitulo_7_continuam_certas():
    assert formatar_reais(5) == "R$ 0,05"
    assert ler_centavos("1.000,50") == 100050
    assert situacao_do_limite(40000, 50000) == "perto"


def test_total_por_categoria():
    assert total_por_categoria(GASTOS) == {"Mercado": 30180,
                                           "Transporte": 450}


def test_total_geral_e_de_lista_vazia():
    assert total_geral(GASTOS) == 30630
    assert total_geral([]) == 0


def test_arquivo_que_nao_existe_e_lista_vazia(tmp_path):
    assert carregar_gastos(tmp_path / "nao-existe.csv") == []


def test_salvar_e_carregar_devolve_o_mesmo(tmp_path):
    arquivo = tmp_path / "gastos.csv"
    for gasto in GASTOS:
        salvar_gasto(arquivo, gasto)
    assert carregar_gastos(arquivo) == GASTOS
    assert arquivo.read_text(encoding="utf-8").count("data;") == 1


def test_linha_com_valor_ruim_e_ignorada(tmp_path):
    arquivo = tmp_path / "gastos.csv"
    arquivo.write_text("data;descricao;categoria;valor\n"
                       "2026-12-01;Feira;Mercado;oitenta\n"
                       "2026-12-02;Pão;Mercado;9,80\n", encoding="utf-8")
    assert [g["centavos"] for g in carregar_gastos(arquivo)] == [980]


def test_exemplo_do_livro():
    gastos = carregar_gastos("gastos.csv")
    assert len(gastos) == 8
    dezembro = gastos_do_mes(gastos, 2026, 12)
    assert formatar_reais(total_geral(dezembro)) == "R$ 418,80"


def test_maiores_gastos_vem_do_maior_para_o_menor():
    descricoes = [g["descricao"] for g in maiores_gastos(GASTOS, 2)]
    assert descricoes == ["Supermercado", "Feira"]


def test_maiores_gastos_com_menos_gastos_que_o_pedido():
    assert maiores_gastos(GASTOS[:1], 3) == GASTOS[:1]
    assert maiores_gastos([], 3) == []


def test_maiores_gastos_nao_muda_a_lista_original():
    copia = list(GASTOS)
    maiores_gastos(GASTOS)
    assert GASTOS == copia


def test_gastos_do_mes_separa_por_mes_e_ano():
    gastos = GASTOS + [{"data": "2025-12-10", "descricao": "Antigo",
                        "categoria": "Mercado", "centavos": 100}]
    assert len(gastos_do_mes(gastos, 2026, 12)) == 3
    assert len(gastos_do_mes(gastos, 2025, 12)) == 1
    assert gastos_do_mes(gastos, 2026, 11) == []


def test_relatorio_ordena_categorias_e_mostra_percentual():
    texto = relatorio_do_mes(GASTOS, 2026, 12)
    assert texto.splitlines() == [
        "Relatório de 12/2026",
        "  Mercado: R$ 301,80 (98%)",
        "  Transporte: R$ 4,50 (1%)",
        "  Total: R$ 306,30",
    ]


def test_relatorio_de_mes_vazio():
    texto = relatorio_do_mes(GASTOS, 2026, 1)
    assert "Nenhum gasto neste mês." in texto

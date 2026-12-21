# Testes do Cofrinho, capítulo 7. Rode nesta pasta: python -m pytest
from cofrinho import formatar_reais, ler_centavos, situacao_do_limite


def test_formata_reais_com_dois_digitos_de_centavos():
    assert formatar_reais(1250) == "R$ 12,50"
    assert formatar_reais(5) == "R$ 0,05"
    assert formatar_reais(0) == "R$ 0,00"


def test_le_valor_com_virgula_ou_ponto():
    assert ler_centavos("12,50") == 1250
    assert ler_centavos("12.50") == 1250
    assert ler_centavos("12") == 1200


def test_le_valor_com_separador_de_milhar():
    assert ler_centavos("1.000,50") == 100050


def test_aceita_espacos_e_cifrao():
    assert ler_centavos("  R$ 12,50 ") == 1250


def test_arredonda_para_o_centavo():
    assert ler_centavos("0,29") == 29


def test_recusa_o_que_nao_e_valor():
    assert ler_centavos("doze") is None
    assert ler_centavos("") is None


def test_recusa_zero_negativo_e_valores_estranhos():
    assert ler_centavos("0") is None
    assert ler_centavos("-5") is None
    assert ler_centavos("nan") is None
    assert ler_centavos("inf") is None


def test_situacao_do_limite_nas_bordas():
    assert situacao_do_limite(39999, 50000) == "ok"
    assert situacao_do_limite(40000, 50000) == "perto"
    assert situacao_do_limite(50000, 50000) == "perto"
    assert situacao_do_limite(50001, 50000) == "passou"

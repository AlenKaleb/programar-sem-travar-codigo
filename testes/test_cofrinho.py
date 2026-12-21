"""O Cofrinho de cada capítulo faz o que o texto diz que ele faz."""
from conftest import CODIGO, rodar

COFRINHO = CODIGO / "cofrinho"


def test_cap01_soma_os_gastos_do_dia():
    r = rodar(COFRINHO / "cap01" / "cofrinho.py")
    assert r.returncode == 0
    assert r.stdout.strip() == "Gastos de hoje: 124.9"


def test_cap02_guarda_em_centavos_e_mostra_em_reais():
    r = rodar(COFRINHO / "cap02" / "cofrinho.py", "Almoço\n12.5\n")
    assert r.returncode == 0
    assert r.stdout.endswith("Anotado: Almoço, R$ 12,50\n")


def test_cap02_quebra_com_virgula_como_o_capitulo_avisa():
    r = rodar(COFRINHO / "cap02" / "cofrinho.py", "Almoço\n12,50\n")
    assert r.returncode != 0
    assert "ValueError: could not convert string to float: '12,50'" in r.stderr


def test_cap03_aceita_virgula():
    r = rodar(COFRINHO / "cap03" / "cofrinho.py", "Almoço\n12,50\n")
    assert r.returncode == 0
    assert r.stdout.endswith("Anotado: Almoço, R$ 12,50\n")


def test_cap03_explica_valor_que_nao_e_numero():
    r = rodar(COFRINHO / "cap03" / "cofrinho.py", "Almoço\ndoze\n")
    assert r.returncode == 0
    assert '"doze" não é um valor. Use algo como 12,50.' in r.stdout
    assert "Traceback" not in r.stderr


def test_cap03_separador_de_milhar_ainda_nao_e_aceito():
    # Limite dito no capítulo 3: "1.000,50" vira "1.000.50", que não é número.
    r = rodar(COFRINHO / "cap03" / "cofrinho.py", "Aluguel\n1.000,50\n")
    assert '"1.000,50" não é um valor' in r.stdout


def test_centavos_pequenos_ganham_zero_a_esquerda():
    r = rodar(COFRINHO / "cap03" / "cofrinho.py", "Bala\n0,05\n")
    assert r.stdout.endswith("Anotado: Bala, R$ 0,05\n")


# ------------------------------------------------------------ capítulos 4 a 12
import subprocess  # noqa: E402
import sys  # noqa: E402

import pytest  # noqa: E402

from conftest import importar  # noqa: E402

SESSAO = "Mercado\n300\nFarmácia\n110\nCinema\ndoze\nCinema\n100\n\n"


@pytest.mark.parametrize("capitulo", ["cap04", "cap05", "cap06", "cap07"])
def test_sessao_do_capitulo_4_da_o_mesmo_resultado(capitulo):
    r = rodar(COFRINHO / capitulo / "cofrinho.py", SESSAO)
    assert r.returncode == 0, r.stderr
    assert "Cuidado: você já usou 80% do limite." in r.stdout
    assert "Atenção: você passou do limite do mês." in r.stdout
    assert '"doze" não é um valor. Use algo como 12,50.' in r.stdout
    assert r.stdout.endswith("3 gastos anotados. Total: R$ 510,00\n")


def test_cap05_quebra_com_nan_como_o_capitulo_7_mostra():
    ler_centavos = importar(COFRINHO / "cap05" / "cofrinho.py").ler_centavos
    with pytest.raises(ValueError):
        ler_centavos("nan")
    assert ler_centavos("-5") == -500
    assert ler_centavos("1.000,50") is None


def test_cap06_versao_com_defeito_perde_o_alerta_de_80():
    defeito = importar(COFRINHO / "cap06" / "defeito" / "cofrinho.py")
    certo = importar(COFRINHO / "cap06" / "cofrinho.py")
    assert defeito.situacao_do_limite(41000, 50000) == "ok"
    assert certo.situacao_do_limite(41000, 50000) == "perto"
    r = rodar(COFRINHO / "cap06" / "defeito" / "cofrinho.py", "Mercado\n410\n\n")
    assert "Cuidado" not in r.stdout


@pytest.mark.parametrize("capitulo", ["cap07", "cap08", "cap09", "cap10", "cap11", "cap12"])
def test_testes_do_proprio_cofrinho_passam(capitulo):
    """Cada etapa traz o test_cofrinho.py que o leitor escreve; ele tem de passar."""
    r = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"],
                       cwd=COFRINHO / capitulo, capture_output=True, text=True, timeout=60)
    assert r.returncode == 0, r.stdout[-2000:]


def test_cap09_sugestao_da_ia_sem_reverse_devolve_os_menores():
    """O capítulo 9 mostra uma sugestão 'quase certa'; aqui está o que ela faria."""
    cofrinho = importar(COFRINHO / "cap09" / "cofrinho.py")
    gastos = cofrinho.carregar_gastos(COFRINHO / "cap09" / "gastos.csv")
    sugestao = sorted(gastos, key=lambda g: g["centavos"])[:3]
    assert [g["descricao"] for g in sugestao] == ["Ônibus", "Padaria", "Aplicativo de corrida"]
    certo = [g["descricao"] for g in cofrinho.maiores_gastos(gastos)]
    assert certo == ["Supermercado", "Feira", "Cinema"]


def test_cap12_menu_responde_opcao_invalida_e_sai(tmp_path):
    copia = tmp_path / "cofrinho.py"
    copia.write_text((COFRINHO / "cap12" / "cofrinho.py").read_text(encoding="utf-8"), encoding="utf-8")
    r = rodar(copia, "9\n3\n0\n")
    assert 'Opção "9" não existe. Use 1, 2, 3 ou 0.' in r.stdout
    assert "Maiores gastos:" in r.stdout
    assert r.stdout.rstrip().endswith("Até a próxima.")

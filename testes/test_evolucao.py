"""Contratos que atravessam os capítulos do mesmo projeto."""
from datetime import date
import ast

import pytest

from conftest import CODIGO, importar


def etapa(numero):
    return importar(CODIGO / 'cofrinho' / f'cap{numero:02d}' / 'cofrinho.py')


@pytest.mark.parametrize('destino', range(8, 13))
def test_csv_criado_no_cap08_continua_legivel(destino, tmp_path):
    origem = etapa(8)
    arquivo = tmp_path / 'gastos.csv'
    gasto = {'data': '2026-12-05', 'descricao': 'Pão; café',
             'categoria': 'Alimentação', 'centavos': 1250}
    origem.salvar_gasto(arquivo, gasto)
    carregado = etapa(destino).carregar_gastos(arquivo)
    assert carregado == [gasto]


@pytest.mark.parametrize('origem', range(8, 13))
def test_versoes_posteriores_preservam_o_formato_do_cap08(origem, tmp_path):
    arquivo = tmp_path / 'gastos.csv'
    gasto = {'data': '2026-12-06', 'descricao': 'Café',
             'categoria': 'Alimentação', 'centavos': 5}
    etapa(origem).salvar_gasto(arquivo, gasto)
    assert etapa(8).carregar_gastos(arquivo) == [gasto]
    assert arquivo.read_text(encoding='utf-8').splitlines()[0] == (
        'data;descricao;categoria;valor')


@pytest.mark.parametrize('numero', range(8, 13))
def test_entrada_invalida_preserva_arquivo_e_memoria(numero, tmp_path,
                                                   monkeypatch):
    programa = etapa(numero)
    arquivo = tmp_path / 'gastos.csv'
    gasto = {'data': '2026-12-05', 'descricao': 'Feira',
             'categoria': 'Mercado', 'centavos': 1000}
    programa.salvar_gasto(arquivo, gasto)
    gastos = programa.carregar_gastos(arquivo)
    antes = arquivo.read_bytes()
    respostas = iter(['Compra inválida', 'Mercado', 'doze'])
    monkeypatch.setattr('builtins.input', lambda pergunta: next(respostas))
    monkeypatch.setattr(programa, 'ARQUIVO', arquivo)
    assert programa.anotar(gastos) is True
    assert gastos == [gasto]
    assert arquivo.read_bytes() == antes


@pytest.mark.parametrize('numero,alerta', [(11, True), (12, False)])
def test_cap12_reutiliza_filtro_para_corrigir_alerta_do_cap11(
        numero, alerta, tmp_path, monkeypatch, capsys):
    programa = etapa(numero)

    class RelogioFixo(date):
        @classmethod
        def today(cls):
            return cls(2026, 12, 19)

    arquivo = tmp_path / 'gastos.csv'
    antigo = {'data': '2026-11-01', 'descricao': 'Gasto antigo',
              'categoria': 'Mercado', 'centavos': 60000}
    programa.salvar_gasto(arquivo, antigo)
    gastos = programa.carregar_gastos(arquivo)
    respostas = iter(['Café de dezembro', 'Alimentação', '12,50'])
    monkeypatch.setattr('builtins.input', lambda pergunta: next(respostas))
    monkeypatch.setattr(programa, 'ARQUIVO', arquivo)
    monkeypatch.setattr(programa, 'date', RelogioFixo)
    assert programa.anotar(gastos) is True
    assert ('Atenção:' in capsys.readouterr().out) is alerta
    assert programa.total_geral(gastos) == 61250
    assert programa.total_geral(programa.gastos_do_mes(gastos, 2026, 12)) == 1250
    assert programa.carregar_gastos(arquivo) == gastos


def test_cap10_preserva_programa_executavel_do_cap09():
    base = CODIGO / 'cofrinho'
    anterior = ast.parse((base / 'cap09/cofrinho.py').read_text(encoding='utf-8'))
    atual = ast.parse((base / 'cap10/cofrinho.py').read_text(encoding='utf-8'))
    assert ast.dump(atual) == ast.dump(anterior)

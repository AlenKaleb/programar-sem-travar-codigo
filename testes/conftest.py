"""Ferramentas comuns aos testes: rodar um programa com o que a pessoa digitaria."""
from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

import pytest

CODIGO = Path(__file__).resolve().parent.parent

# Quem estuda confere a pasta exercicios/; o repositório confere solucoes/.
ALVO = os.environ.get("ALVO", "exercicios")


def rodar(caminho: Path, digitado: str = "") -> subprocess.CompletedProcess:
    """Roda o programa como no terminal e devolve o que ele mostrou."""
    ambiente = {**os.environ, "PYTHONIOENCODING": "utf-8", "PYTHONUTF8": "1"}
    return subprocess.run([sys.executable, str(caminho)], input=digitado, capture_output=True,
                          text=True, encoding="utf-8", timeout=10, env=ambiente)


@pytest.fixture
def exercicio():
    def _caminho(capitulo: int, nome: str) -> Path:
        return CODIGO / ALVO / f"cap{capitulo:02d}" / nome
    return _caminho


def importar(caminho: Path):
    """Carrega um arquivo .py como módulo, para testar as funções dele."""
    import importlib.util
    nome = f"{caminho.parent.name}_{caminho.stem}"
    spec = importlib.util.spec_from_file_location(nome, caminho)
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo

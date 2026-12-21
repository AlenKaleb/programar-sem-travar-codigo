"""Confere seus exercícios.

    python verificar.py 2          confere os exercícios do capítulo 2
    python verificar.py            confere todos

Cada teste que passa é um exercício certo. Quando um falha, a mensagem
diz o que o programa mostrou e o que era esperado.
"""
import os
import subprocess
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent


def main() -> int:
    try:
        import pytest  # noqa: F401
    except ImportError:
        print("Falta o pytest. Instale com:  python -m pip install pytest")
        return 1
    filtro = []
    if len(sys.argv) > 1:
        filtro = ["-k", f"cap{int(sys.argv[1]):02d}"]
    ambiente = {**os.environ, "ALVO": os.environ.get("ALVO", "exercicios")}
    comando = [sys.executable, "-m", "pytest", str(AQUI / "testes" / "test_exercicios.py"),
               "-q", "--no-header", "-p", "no:cacheprovider", *filtro]
    return subprocess.call(comando, env=ambiente, cwd=AQUI)


if __name__ == "__main__":
    sys.exit(main())

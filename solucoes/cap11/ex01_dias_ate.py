# Exercício 11.1: quantos dias faltam (solução).
from datetime import date


def dias_ate(data_texto, hoje):
    alvo = date.fromisoformat(data_texto)
    return (alvo - hoje).days

# Exercício 8.2: médias de um arquivo CSV (solução).
import csv


def medias(caminho):
    somas = {}
    provas = {}
    with open(caminho, encoding="utf-8", newline="") as arquivo:
        for linha in csv.DictReader(arquivo, delimiter=";"):
            aluno = linha["aluno"]
            nota = float(linha["nota"].replace(",", "."))
            somas[aluno] = somas.get(aluno, 0) + nota
            provas[aluno] = provas.get(aluno, 0) + 1
    resultado = {}
    for aluno in somas:
        resultado[aluno] = somas[aluno] / provas[aluno]
    return resultado

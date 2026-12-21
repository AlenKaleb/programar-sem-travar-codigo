# Exercício 5.2: iniciais de um nome (solução).
LIGACOES = ["da", "de", "do", "das", "dos"]


def iniciais(nome):
    letras = ""
    for parte in nome.split():
        if parte.lower() not in LIGACOES:
            letras = letras + parte[0].upper()
    return letras

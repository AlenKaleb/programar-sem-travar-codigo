# Exercício 11.2: a categoria que mais aparece (solução).
from collections import Counter


def mais_comum(categorias):
    if not categorias:
        return None
    return Counter(categorias).most_common(1)[0][0]

# Material complementar de *Programar sem travar*

[![testes](https://github.com/AlenKaleb/programar-sem-travar-codigo/actions/workflows/testes.yml/badge.svg)](https://github.com/AlenKaleb/programar-sem-travar-codigo/actions/workflows/testes.yml)

Código, exercícios, soluções e testes do livro *Programar sem travar*, de Alen Kaleb. O material é gratuito e público. O livro traz a explicação, a sequência de aprendizagem e a orientação de cada exercício; este repositório traz os arquivos que você usa enquanto lê.

Tudo o que aparece no livro roda e tem teste. Precisa de Python 3.12 ou mais novo.

## Qual versão usar

Cada edição do livro tem uma versão fixa deste repositório:

| Edição do livro | Versão | Baixar |
| --- | --- | --- |
| 1ª edição, 2026 | `edicao-1` | [codigo.zip](https://github.com/AlenKaleb/programar-sem-travar-codigo/releases/download/edicao-1/codigo.zip) |

A versão da sua edição continua igual ao que o livro descreve. A linha principal do repositório pode receber correções depois; quando uma correção mudar o que o leitor vê, ela entra numa versão nova e fica anotada na página de versões (Releases).

## Como baixar sem saber Git

O Git só aparece no capítulo 10 do livro. Até lá:

1. Abra a página da versão da sua edição, por exemplo [edicao-1](https://github.com/AlenKaleb/programar-sem-travar-codigo/releases/tag/edicao-1).
2. Clique em `codigo.zip`.
3. Descompacte dentro da sua pasta de estudos. Aparece a pasta `codigo`, a mesma que o livro cita.

Se preferir, o botão verde **Code**, depois **Download ZIP**, baixa a linha principal. A pasta descompactada terá outro nome, e é ela que faz o papel de `codigo/`.

## O que tem aqui

A [matriz de evolução](EVOLUCAO.md) conecta as doze etapas do mesmo Cofrinho.

| Pasta | O que tem |
| --- | --- |
| `cofrinho/capNN/` | O Cofrinho como ele fica no fim de cada capítulo |
| `cofrinho/cap06/defeito/` | O Cofrinho com o defeito que o capítulo 6 investiga |
| `exercicios/capNN/` | Os exercícios do "Para fixar", para você resolver |
| `solucoes/capNN/` | Uma solução possível de cada exercício. Olhe só depois de tentar |
| `testes/` | Os testes que conferem o Cofrinho e os seus exercícios |
| `verificar.py` | Confere os seus exercícios de um capítulo |

## Conferir seus exercícios

Abra o terminal dentro da pasta `codigo` e rode:

```bash
python -m pip install -r requirements.txt
python verificar.py 2
```

No Windows, troque `python` por `py` se o primeiro não funcionar. O número é o capítulo; sem número, confere todos. Teste que passa é exercício certo. Teste que falha diz o que o seu programa mostrou e o que era esperado.

## Conferir o código do livro

```bash
ALVO=solucoes python -m pytest testes -q
```

No PowerShell: `$env:ALVO="solucoes"; python -m pytest testes -q`.

Para conferir os contratos entre capítulos: `python -m pytest testes/test_evolucao.py -q`.

## Licença

O código deste repositório está sob a [licença MIT](LICENSE): você pode usar, copiar e modificar, inclusive no seu portfólio. A licença vale só para este material. O texto do livro *Programar sem travar* tem direitos reservados e não está aqui.

Sistemas, pessoas e dados dos exemplos são fictícios. Os exemplos ensinam conceitos e não são produto pronto para produção.

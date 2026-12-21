# Um projeto, doze etapas

Use a pasta de cada capítulo para conferir o estado completo do mesmo Cofrinho. Os diretórios são retratos didáticos sucessivos, não doze projetos independentes. Até o capítulo 7, os dados existem somente em memória; do capítulo 8 em diante, o formato CSV é preservado.

| Etapa | Parte do quê | Acrescenta | Preserva ou verifica |
| --- | --- | --- | --- |
| 01 | Primeiro programa | Soma de três gastos fixos | Saída `Gastos de hoje: 124.9` |
| 02 | Representação decimal observada em 01 | Entrada e centavos inteiros | Apresentação em reais |
| 03 | Entrada de 02 | Vírgula e tratamento de ValueError | Ponto decimal e centavos pequenos |
| 04 | Conversão de 03 | Repetição, quantidade, total e alertas | Entrada inválida não soma |
| 05 | Cadastro completo de 04 | Funções e contratos explícitos | Mesma sessão, mesmos resultados |
| 06 | Funções de 05 | Investigação e correção do percentual | Mesma assinatura e vocabulário |
| 07 | Correção de 06 | Testes, formatos e validações adicionais | Casos que já funcionavam |
| 08 | Contratos testados de 07 | Dicionários, categorias e CSV | Centavos nos cálculos; dados ao reabrir |
| 09 | Lista persistida de 08 | Consulta de maiores gastos | Lista original e formato CSV |
| 10 | Código de 09, sem modificação | Histórico, documentação e recuperação | Mesmo programa executável |
| 11 | Modelo e consultas de 09 | Filtro de período e relatório mensal | Dados gravados em 08 e contratos anteriores |
| 12 | Filtro testado de 11 | Menu e alerta com o mês correto | CSV e funções já construídas |

## Conferir a continuidade

Na pasta `codigo/`, execute:

```text
python -m pytest testes/test_evolucao.py -q
```

Os testes gravam arquivos temporários e verificam:

1. Um CSV escrito no capítulo 8 é lido nas etapas 8 a 12, inclusive com acentos e separador dentro de um campo.
2. As etapas posteriores continuam gravando o formato que a etapa 8 consegue ler.
3. Entrada inválida não altera o arquivo nem a lista carregada.
4. O mesmo cenário reproduz o alerta incorreto do capítulo 11 e confirma a correção do capítulo 12, com data fixa.
5. O programa executável da etapa 10 é igual ao da 9, pois o incremento ali é a disciplina de desenvolvimento.

Para conferir também exercícios e soluções, use as instruções do README. Os arquivos em `exercicios/` contêm trabalho a completar; os testes de soluções devem rodar com `ALVO=solucoes`.

## O que os diagramas representam

Cada capítulo mostra a execução das funções que já existem naquela etapa. O C4 descreve contexto, contêineres e implantação. Funções do mesmo `cofrinho.py` não são apresentadas como serviços independentes. O apêndice do livro reúne o estado final e os ADRs explicam o motivo de cada mudança.

O programa final permanece didático e local. A opção 3 ordena a lista inteira, não somente o mês corrente; datas e arquivos malformados, escrita concorrente e recuperação após falhas exigem evoluções próprias.

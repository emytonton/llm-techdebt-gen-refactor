# Resumo dos resultados

Modelos: Gemini 3.5 Flash-Lite (`gemini-3.5-flash-lite`), Nemotron 3 Ultra (`nvidia/nemotron-3-ultra-550b-a55b`, slot `gpt` nos scripts e pastas) e Gemma 4 31B (`gemma-4-31b-it`, slot `open`).

Configuração: ClassEval, RUNS=1, temperatura 0, SonarQube 26.12 Community com o perfil `Sonar way comprehensive`. As tabelas consideram as 95 tarefas cuja solução de referência passa em todos os testes no ambiente de execução. Valores de p do teste de Wilcoxon signed-rank; p (Holm) corrige por Holm dentro de cada comparação e modelo, sobre as métricas; tamanho de efeito pelo Cliff's delta. `td_density` é `sqale_index` dividido por `ncloc`. `mi_nodoc` é o Maintainability Index calculado depois de remover as docstrings, já que as soluções humanas do ClassEval não têm docstrings e o código gerado tem.

O Gemma 4 31B não tem saída para todas as tarefas: 16 chamadas à API falharam (6 no prompt simple, 2 no quality e 8 na refatoração) e não foram repetidas. Entre as 95 tarefas analisadas, ele tem 93 arquivos em gerado quality, 89 arquivos em gerado simple, 87 arquivos em refatorado simple. As comparações pareadas usam só as tarefas presentes nos dois lados.

Fonte: `results/tables/`.

## Correção funcional (pass@1)

pass@1 é a fração de classes que passam em todos os testes; a taxa média é a fração média de testes que passam por classe.

| Etapa | Prompt | Modelo | Arquivos | pass@1 | Taxa média de testes |
|---|---|---|---|---|---|
| referência | none | humano | 95 | 1.000 | 1.000 |
| gerado | simple | Gemini 3.5 Flash-Lite | 95 | 0.442 | 0.880 |
| gerado | simple | Nemotron 3 Ultra | 95 | 0.505 | 0.889 |
| gerado | simple | Gemma 4 31B | 89 | 0.506 | 0.893 |
| gerado | quality | Gemini 3.5 Flash-Lite | 95 | 0.421 | 0.867 |
| gerado | quality | Nemotron 3 Ultra | 95 | 0.463 | 0.891 |
| gerado | quality | Gemma 4 31B | 93 | 0.516 | 0.904 |
| refatorado | simple | Gemini 3.5 Flash-Lite | 95 | 0.411 | 0.850 |
| refatorado | simple | Nemotron 3 Ultra | 95 | 0.442 | 0.783 |
| refatorado | simple | Gemma 4 31B | 87 | 0.529 | 0.916 |

## QP1: dívida técnica do código gerado (prompt simple) vs humano

Pares por modelo: Gemini 3.5 Flash-Lite 95, Nemotron 3 Ultra 95, Gemma 4 31B 89.

| Modelo | Métrica | Mediana gerado | Mediana humano | p | p (Holm) | Cliff's delta | Magnitude |
|---|---|---|---|---|---|---|---|
| Gemini 3.5 Flash-Lite | td_density | 0.000 | 0.000 | 0.165 | 0.495 | -0.054 | negligible |
| Gemini 3.5 Flash-Lite | sqale_index | 0 | 0 | 0.537 | 0.797 | -0.038 | negligible |
| Gemini 3.5 Flash-Lite | code_smells | 0 | 0 | 0.061 | 0.243 | -0.059 | negligible |
| Gemini 3.5 Flash-Lite | cognitive_complexity | 8 | 9 | 0.399 | 0.797 | 0.014 | negligible |
| Gemini 3.5 Flash-Lite | mi | 68.39 | 53.42 | < 0.001 | < 0.001 | 0.496 | large |
| Gemini 3.5 Flash-Lite | mi_nodoc | 60.57 | 53.42 | < 0.001 | 0.006 | 0.239 | small |
| Gemini 3.5 Flash-Lite | cc_mean | 2.57 | 2.40 | 0.001 | 0.006 | 0.097 | negligible |
| Nemotron 3 Ultra | td_density | 0.000 | 0.000 | 0.004 | 0.017 | -0.115 | negligible |
| Nemotron 3 Ultra | sqale_index | 0 | 0 | 0.068 | 0.182 | -0.100 | negligible |
| Nemotron 3 Ultra | code_smells | 0 | 0 | 0.002 | 0.011 | -0.102 | negligible |
| Nemotron 3 Ultra | cognitive_complexity | 7 | 9 | 0.951 | 0.951 | -0.067 | negligible |
| Nemotron 3 Ultra | mi | 67.31 | 53.42 | < 0.001 | < 0.001 | 0.491 | large |
| Nemotron 3 Ultra | mi_nodoc | 60.88 | 53.42 | < 0.001 | 0.001 | 0.276 | small |
| Nemotron 3 Ultra | cc_mean | 2.40 | 2.40 | 0.061 | 0.182 | -0.006 | negligible |
| Gemma 4 31B | td_density | 0.000 | 0.000 | < 0.001 | 0.002 | -0.135 | negligible |
| Gemma 4 31B | sqale_index | 0 | 0 | 0.001 | 0.003 | -0.132 | negligible |
| Gemma 4 31B | code_smells | 0 | 0 | < 0.001 | 0.002 | -0.129 | negligible |
| Gemma 4 31B | cognitive_complexity | 5 | 8 | < 0.001 | < 0.001 | -0.192 | small |
| Gemma 4 31B | mi | 68.35 | 53.63 | < 0.001 | < 0.001 | 0.457 | medium |
| Gemma 4 31B | mi_nodoc | 67.94 | 53.63 | < 0.001 | < 0.001 | 0.360 | medium |
| Gemma 4 31B | cc_mean | 2.18 | 2.37 | 0.371 | 0.371 | -0.081 | negligible |

`duplicated_lines` é 0 em todas as variantes, portanto o teste não se aplica.

## QP2: code smells mais frequentes no código gerado

A contagem soma os dois prompts (simple e quality) e os três modelos: 315 code smells (Gemini 3.5 Flash-Lite 120, Nemotron 3 Ultra 105, Gemma 4 31B 90). Para comparação, as soluções humanas têm 99.

| # | Regra | Nome | Ocorrências | Participação |
|---|---|---|---|---|
| 1 | python:S117 | Local variable and function parameter names should comply with a naming convention | 81 | 25.7% |
| 2 | python:S1186 | Functions and methods should not be empty | 47 | 14.9% |
| 3 | python:S3776 | Cognitive Complexity of functions should not be too high | 43 | 13.7% |
| 4 | python:S100 | Method names should comply with a naming convention | 35 | 11.1% |
| 5 | python:S116 | Field names should comply with a naming convention | 23 | 7.3% |
| 6 | python:S5886 | Function return types should be consistent with their type hint | 20 | 6.3% |
| 7 | python:S1192 | String literals should not be duplicated | 12 | 3.8% |
| 8 | python:S5713 | A subclass should not be in the same "except" statement as a parent class | 12 | 3.8% |
| 9 | python:S125 | Sections of code should not be commented out | 7 | 2.2% |
| 10 | python:S1481 | Unused local variables should be removed | 7 | 2.2% |

## QP3: código refatorado vs gerado (prompt simple)

Pares por modelo: Gemini 3.5 Flash-Lite 95, Nemotron 3 Ultra 95, Gemma 4 31B 87.

| Modelo | Métrica | Mediana refatorado | Mediana gerado | p | p (Holm) | Cliff's delta | Magnitude |
|---|---|---|---|---|---|---|---|
| Gemini 3.5 Flash-Lite | td_density | 0.000 | 0.000 | 0.001 | 0.003 | -0.116 | negligible |
| Gemini 3.5 Flash-Lite | sqale_index | 0 | 0 | < 0.001 | 0.002 | -0.124 | negligible |
| Gemini 3.5 Flash-Lite | code_smells | 0 | 0 | 0.001 | 0.003 | -0.113 | negligible |
| Gemini 3.5 Flash-Lite | cognitive_complexity | 5 | 8 | < 0.001 | < 0.001 | -0.233 | small |
| Gemini 3.5 Flash-Lite | mi | 71.54 | 68.39 | < 0.001 | < 0.001 | 0.159 | small |
| Gemini 3.5 Flash-Lite | mi_nodoc | 56.29 | 60.57 | 0.012 | 0.012 | -0.141 | negligible |
| Gemini 3.5 Flash-Lite | cc_mean | 2.38 | 2.57 | < 0.001 | < 0.001 | -0.142 | negligible |
| Nemotron 3 Ultra | td_density | 0.000 | 0.000 | 0.744 | 1.000 | 0.018 | negligible |
| Nemotron 3 Ultra | sqale_index | 0 | 0 | 0.812 | 1.000 | 0.019 | negligible |
| Nemotron 3 Ultra | code_smells | 0 | 0 | 0.624 | 1.000 | 0.036 | negligible |
| Nemotron 3 Ultra | cognitive_complexity | 6 | 7 | < 0.001 | < 0.001 | -0.110 | negligible |
| Nemotron 3 Ultra | mi | 69.19 | 67.31 | 0.732 | 1.000 | 0.055 | negligible |
| Nemotron 3 Ultra | mi_nodoc | 59.59 | 60.88 | 0.041 | 0.207 | -0.077 | negligible |
| Nemotron 3 Ultra | cc_mean | 2.17 | 2.40 | < 0.001 | < 0.001 | -0.163 | small |
| Gemma 4 31B | td_density | 0.000 | 0.000 | 0.052 | 0.260 | -0.062 | negligible |
| Gemma 4 31B | sqale_index | 0 | 0 | 0.091 | 0.260 | -0.065 | negligible |
| Gemma 4 31B | code_smells | 0 | 0 | 0.068 | 0.260 | -0.059 | negligible |
| Gemma 4 31B | cognitive_complexity | 4 | 5 | < 0.001 | < 0.001 | -0.193 | small |
| Gemma 4 31B | mi | 70.52 | 67.76 | 0.055 | 0.260 | 0.078 | negligible |
| Gemma 4 31B | mi_nodoc | 66.07 | 67.52 | 0.296 | 0.296 | 0.042 | negligible |
| Gemma 4 31B | cc_mean | 2.14 | 2.18 | < 0.001 | < 0.001 | -0.118 | negligible |

Total de code smells no código refatorado: Gemini 3.5 Flash-Lite 45 (gerado simple: 69), Nemotron 3 Ultra 71 (gerado simple: 57), Gemma 4 31B 31 (gerado simple: 43).
Regra mais frequente no código refatorado: Gemini 3.5 Flash-Lite python:S117 (14), Nemotron 3 Ultra python:S6546 (28), Gemma 4 31B python:S117 (11).

### Preservação de comportamento

| Modelo | Pares | Passavam antes | Preservados | Quebrados | Corrigidos | Taxa de preservação |
|---|---|---|---|---|---|---|
| Gemini 3.5 Flash-Lite | 95 | 42 | 39 | 3 | 0 | 0.929 |
| Nemotron 3 Ultra | 95 | 48 | 42 | 6 | 0 | 0.875 |
| Gemma 4 31B | 87 | 44 | 44 | 0 | 2 | 1.000 |

## QP4: prompt quality vs simple (código gerado)

Pares por modelo: Gemini 3.5 Flash-Lite 95, Nemotron 3 Ultra 95, Gemma 4 31B 88.

| Modelo | Métrica | Mediana quality | Mediana simple | p | p (Holm) | Cliff's delta | Magnitude |
|---|---|---|---|---|---|---|---|
| Gemini 3.5 Flash-Lite | td_density | 0.000 | 0.000 | 0.005 | 0.022 | -0.080 | negligible |
| Gemini 3.5 Flash-Lite | sqale_index | 0 | 0 | 0.010 | 0.029 | -0.076 | negligible |
| Gemini 3.5 Flash-Lite | code_smells | 0 | 0 | 0.003 | 0.016 | -0.064 | negligible |
| Gemini 3.5 Flash-Lite | cognitive_complexity | 7 | 8 | < 0.001 | 0.004 | -0.086 | negligible |
| Gemini 3.5 Flash-Lite | mi | 68.72 | 68.39 | 0.038 | 0.077 | 0.051 | negligible |
| Gemini 3.5 Flash-Lite | mi_nodoc | 59.19 | 60.57 | 0.725 | 0.725 | -0.042 | negligible |
| Gemini 3.5 Flash-Lite | cc_mean | 2.43 | 2.57 | 0.002 | 0.012 | -0.055 | negligible |
| Nemotron 3 Ultra | td_density | 0.000 | 0.000 | 0.308 | 0.714 | -0.031 | negligible |
| Nemotron 3 Ultra | sqale_index | 0 | 0 | 0.178 | 0.714 | -0.042 | negligible |
| Nemotron 3 Ultra | code_smells | 0 | 0 | 0.180 | 0.714 | -0.037 | negligible |
| Nemotron 3 Ultra | cognitive_complexity | 7 | 7 | 0.003 | 0.019 | -0.043 | negligible |
| Nemotron 3 Ultra | mi | 68.48 | 67.31 | 0.101 | 0.503 | 0.025 | negligible |
| Nemotron 3 Ultra | mi_nodoc | 58.43 | 60.88 | 0.242 | 0.714 | -0.066 | negligible |
| Nemotron 3 Ultra | cc_mean | 2.40 | 2.40 | 0.009 | 0.054 | -0.036 | negligible |
| Gemma 4 31B | td_density | 0.000 | 0.000 | 0.986 | 1.000 | 0.022 | negligible |
| Gemma 4 31B | sqale_index | 0 | 0 | 0.480 | 1.000 | 0.012 | negligible |
| Gemma 4 31B | code_smells | 0 | 0 | 0.666 | 1.000 | 0.020 | negligible |
| Gemma 4 31B | cognitive_complexity | 4.5 | 5 | < 0.001 | < 0.001 | -0.102 | negligible |
| Gemma 4 31B | mi | 69.31 | 68.91 | 0.795 | 1.000 | 0.028 | negligible |
| Gemma 4 31B | mi_nodoc | 67.60 | 68.29 | 0.151 | 0.757 | 0.025 | negligible |
| Gemma 4 31B | cc_mean | 2.20 | 2.20 | 0.008 | 0.048 | -0.068 | negligible |

## Comparação entre modelos (código gerado, prompt simple)

Kruskal-Wallis entre os três modelos, com post-hoc de Dunn e correção de Holm.

| Métrica | H | p (Kruskal-Wallis) | p Dunn (Holm), Gemini 3.5 Flash-Lite vs Nemotron 3 Ultra | p Dunn (Holm), Gemini 3.5 Flash-Lite vs Gemma 4 31B | p Dunn (Holm), Nemotron 3 Ultra vs Gemma 4 31B |
|---|---|---|---|---|---|
| td_density | 2.309 | 0.315 | 0.732 | 0.395 | 0.732 |
| sqale_index | 2.804 | 0.246 | 0.737 | 0.283 | 0.737 |
| code_smells | 1.932 | 0.381 | 0.928 | 0.494 | 0.928 |
| cognitive_complexity | 7.886 | 0.019 | 0.317 | 0.016 | 0.146 |
| mi | 0.076 | 0.963 | 1.000 | 1.000 | 1.000 |
| mi_nodoc | 8.869 | 0.012 | 0.532 | 0.013 | 0.051 |
| cc_mean | 5.579 | 0.061 | 0.413 | 0.055 | 0.413 |

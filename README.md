# llm-techdebt-gen-refactor

Pacote de replicação do estudo **"LLMs Criam ou Pagam Dívida Técnica? Uma Análise da Geração e Refatoração de Código"**.

O estudo avalia a dívida técnica do código Python gerado por LLMs, comparado com soluções escritas por humanos, e verifica se as mesmas LLMs conseguem reduzir essa dívida ao refatorar o próprio código sem quebrar a funcionalidade.

## Questões de pesquisa

| QP | Pergunta |
|----|----------|
| QP1 | O código gerado por LLMs tem mais ou menos dívida técnica que soluções escritas por humanos para as mesmas tarefas? |
| QP2 | Quais tipos de dívida técnica (code smells) aparecem com mais frequência no código gerado? |
| QP3 | Quando solicitadas a refatorar, as LLMs reduzem a dívida técnica sem quebrar a funcionalidade? |
| QP4 | Um prompt que pede qualidade explicitamente reduz a dívida técnica em relação a um prompt simples? |

## Desenho do estudo

1. **Dataset:** [ClassEval](https://github.com/FudanSELab/ClassEval), 100 tarefas de geração de classes Python com solução de referência e testes unitários.
2. **Geração:** cada LLM implementa as classes a partir do esqueleto da tarefa (prompts `simple` e `quality`).
3. **Refatoração:** a mesma LLM refatora o código que gerou.
4. **Correção:** o código de cada etapa é executado contra os testes do ClassEval.
5. **Dívida técnica:** SonarQube (índice SQALE, densidade de dívida, code smells, complexidade cognitiva, duplicação) e radon (Maintainability Index, complexidade ciclomática).
6. **Estatística:** Wilcoxon signed-rank com Cliff's delta para comparações pareadas; Kruskal-Wallis com post-hoc de Dunn (correção de Holm) entre modelos.

A análise considera apenas as tarefas cuja solução de referência passa em todos os testes no ambiente de execução (use `--all-tasks` para incluir todas).

## Estrutura

```
data/classeval/          dataset ClassEval
prompts/                 prompts de geração e refatoração
outputs/reference/       soluções humanas de referência
outputs/generated/       código gerado, em <prompt>/<modelo>/run<n>/
outputs/refactored/      código refatorado, na mesma estrutura
outputs/raw/             respostas completas das LLMs
analysis/tests/          resultados dos testes
analysis/sonar/          métricas e code smells do SonarQube
analysis/radon/          métricas do radon
results/metrics.csv      todas as métricas consolidadas
results/tables/          tabelas estatísticas por QP
results/figures/         figuras do artigo (PDF e PNG)
scripts/                 todo o pipeline
```

## Requisitos

- Python 3.11 ou superior
- Docker (para o SonarQube)
- Chaves gratuitas da NVIDIA (build.nvidia.com) e do Google AI Studio

## Como reproduzir

### 1. Ambiente

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt -r requirements-eval.txt
python scripts/setup_eval.py
cp .env.example .env             # preencha as chaves e os nomes dos modelos
```

Os três modelos usam a API compatível com OpenAI e rodam apenas em camadas gratuitas, sem cobrança:

| Slot | Modelo | Provedor | Cota gratuita |
|------|--------|----------|---------------|
| `gpt` | `nvidia/nemotron-3-ultra-550b-a55b` (pesos abertos) | NVIDIA build.nvidia.com, acesso de teste gratuito | não publicada pela NVIDIA |
| `gemini` | `gemini-3.5-flash-lite` | Google AI Studio, sem billing | 15 req/min e 500 req/dia |
| `open` | `gemma-4-31b-it` (pesos abertos) | Google AI Studio, sem billing | 30 req/min, 16 mil tokens/min e 14.400 req/dia |

Onde gerar cada chave:

- `OPENAI_API_KEY`: chave gerada em https://build.nvidia.com, sem cartão. O endpoint é `OPENAI_BASE_URL=https://integrate.api.nvidia.com/v1`.
- `GEMINI_API_KEY` e `OPEN_MODEL_API_KEY`: a mesma chave do Google AI Studio (https://aistudio.google.com/apikey), em um projeto sem billing ativado.

O slot `gpt` mantém esse nome nos scripts e nas pastas de saída, mas usa o Nemotron 3 Ultra: o plano original era o GPT-4o-mini pelo GitHub Models, que foi desativado em 30 de julho de 2026.

O estudo usa `RUNS=1` por causa das cotas diárias. Com temperatura 0, repetições produziriam respostas praticamente idênticas.

Se um modelo atingir a cota (erro 429 ou de cota diária), troque a chave correspondente no `.env` e rode o mesmo comando de novo: os scripts pulam o que já foi gerado.

### 2. Dataset e soluções de referência

```bash
python scripts/download_dataset.py
```

### 3. Geração e refatoração

```bash
python scripts/generate.py --prompt simple
python scripts/generate.py --prompt quality
python scripts/refactor.py --prompt simple
```

Os scripts retomam de onde pararam: arquivos já gerados são ignorados. Para testar o pipeline com poucas tarefas, use `--limit 3 --runs 1`. Para respeitar limites de requisição de um provedor, rode um modelo por vez com `--models gemini --workers 1`.

### 4. Testes

```bash
python scripts/run_tests.py
```

O código gerado por LLMs é executado localmente. Cada tarefa roda em um diretório temporário isolado e com tempo limite, mas o ideal é executar esta etapa em um container ou máquina descartável.

### 5. SonarQube

```bash
docker compose up -d
```

Acesse `http://localhost:9000` (usuário e senha iniciais `admin`/`admin`), troque a senha, gere um token em *My Account > Security* e coloque em `SONAR_TOKEN` no `.env`. Depois:

```bash
python scripts/sonar_analysis.py
```

Cada variante (referência, modelo, prompt, execução) vira um projeto no SonarQube. Resultados já analisados ficam em cache em `analysis/sonar/raw/`.

Todos os projetos usam o perfil de qualidade Python embutido `Sonar way comprehensive`, que o script aplica a cada projeto antes da análise. O perfil padrão do SonarQube (`Sonar way core`) deixa de fora a maior parte das regras de manutenibilidade, como complexidade cognitiva e strings duplicadas. Para usar outro perfil, defina `SONAR_PYTHON_PROFILE` no `.env`.

### 6. Métricas do radon

```bash
python scripts/radon_metrics.py
```

### 7. Consolidação, estatística e figuras

```bash
python scripts/consolidate.py
python scripts/statistics_report.py
python scripts/plots.py
```

## Métricas

| Métrica | Fonte | Significado |
|---------|-------|-------------|
| `sqale_index` | SonarQube | Esforço estimado, em minutos, para corrigir a dívida técnica |
| `td_density` | derivada | `sqale_index / ncloc`, dívida normalizada pelo tamanho |
| `code_smells` | SonarQube | Quantidade de code smells |
| `cognitive_complexity` | SonarQube | Complexidade cognitiva |
| `duplicated_lines` | SonarQube | Linhas duplicadas |
| `mi` | radon | Maintainability Index |
| `cc_mean`, `cc_max` | radon | Complexidade ciclomática média e máxima por bloco |
| `all_passed`, `pass_rate` | testes do ClassEval | Correção funcional (pass@1) e proporção de testes aprovados |

## Licença

O código e os resultados deste repositório estão sob a licença MIT (veja `LICENSE`). O dataset ClassEval pertence aos seus autores e segue a licença do repositório original.

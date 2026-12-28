Atue como um pesquisador de Epidemiologia Computacional. Crie, execute e valide um projeto simples, claro e bem estruturado para a disciplina de Modelagem Matemático-Computacional Aplicada à Epidemiologia (UFRPE), pronto para subir no GitHub e compilar no Overleaf.

### 1. Tema e Modelo (Simples e Direto)
Título: **"Vacinação Canina e Controle de Surtos: Modelagem Compartimental SIR da Propagação da Raiva Urbana"**.

Use o **modelo compartimental SIR com vacinação** em uma população urbana de $N = 10.000$ cães ao longo de 180 dias ($t \in [0, 180]$ dias):
- $\frac{dS}{dt} = -\beta \frac{S I}{N} - \nu S$
- $\frac{dI}{dt} = \beta \frac{S I}{N} - \gamma I$
- $\frac{dR}{dt} = \gamma I + \nu S$

Onde:
- $S(t)$: cães suscetíveis.
- $I(t)$: cães infectados/transmissores.
- $R(t)$: cães removidos (óbitos pela doença, dada a letalidade próxima de 100%, somados aos cães imunizados por vacinação).
- $\beta$: taxa de transmissão por mordedura/contato por dia.
- $\gamma$: taxa de remoção clínica ($1/\gamma \approx 5$ dias de período infeccioso médio até o óbito, logo $\gamma = 0.2$/dia).
- $\nu$: taxa diária de vacinação de cães suscetíveis.
- Número Básico de Reprodução: $R_0 = \frac{\beta}{\gamma}$.
- Condições iniciais: $I(0) = 10$, $R(0) = 0$, $S(0) = N - I(0)$.

Compare **3 cenários**:
1. **Cenário Base (Sem vacinação):** $\beta = 0.36$, $\gamma = 0.20$ ($R_0 = 1.8$), $\nu = 0$.
2. **Vacinação Moderada:** $\beta = 0.36$, $\gamma = 0.20$, $\nu = 0.01$/dia.
3. **Vacinação Intensiva (Campanha de Bloqueio):** $\beta = 0.36$, $\gamma = 0.20$, $\nu = 0.03$/dia.

### 2. Arquivos a Criar
- `src/sir_raiva.py`: script único e limpo (sem comentários inline) que resolve as EDOs com `scipy.integrate.solve_ivp`, calcula as métricas principais (pico de cães infectados, dia do pico, total acumulado de infectados/óbitos pela doença via $\int \gamma I \, dt$ e redução percentual frente ao cenário base), salva em `results/metrics.csv` e gera 2 figuras em 300 DPI em `figures/`:
  - `figures/fig1_cenarios.png`: comparação das curvas de infectados $I(t)$ nos 3 cenários.
  - `figures/fig2_sir_base.png`: evolução completa de $S(t), I(t), R(t)$ no Cenário Base.
- `paper/main.tex`: artigo científico em **LaTeX** (layout de 2 colunas estilo **Nature Scientific Reports**), em **Português do Brasil**, com **3 a 4 páginas** (dentro do limite de 2 a 6 páginas), contendo:
  - Autor: `Hivison Santos Silva` — Bacharelado em Sistemas de Informação, Universidade Federal Rural de Pernambuco (UFRPE).
  - Seções: Resumo/Abstract, Introdução (relevância da raiva urbana em saúde pública, relação com a meta de vacinação canina da OMS e por que este código é útil), Métodos (equações SIR, $R_0$ e tabela de parâmetros), Resultados (tabela com os números reais da simulação + Figuras 1 e 2), Discussão/Conclusão e seção **Disponibilidade de Código e Prompt de IA** com placeholder `https://github.com/SEU_USUARIO/SEU_REPOSITORIO`.
- `paper/references.bib`: 4 a 5 referências clássicas e verificáveis (Kermack & McKendrick 1927; Anderson & May 1991; Keeling & Rohani 2008; Hampson et al. 2009 sobre dinâmica e eliminação da raiva canina).
- `requirements.txt`: `numpy`, `scipy`, `matplotlib`, `pandas`.
- `README.md`: instruções objetivas de execução e resumo dos resultados.
- `PROMPT_IA.md`: texto integral deste prompt.

### 3. Validação Obrigatória
Execute `python src/sir_raiva.py` no ambiente para garantir que não há erros, que as 2 imagens e o CSV foram gerados e preencha `paper/main.tex` usando apenas os valores reais obtidos na execução.

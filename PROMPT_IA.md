# Registro de Prompts Iterativos e Validação com IA

Este documento registra a sequência de **4 prompts iterativos** utilizada para desenvolver, auditar numericamente, revisar visualmente, redigir em LaTeX e publicar o projeto **"Vacinação Canina e Controle de Surtos: Modelagem Compartimental SIR da Propagação da Raiva Urbana"** (disciplina de Modelagem Matemático-Computacional Aplicada à Epidemiologia — UFRPE).

Cada etapa inclui o respectivo **checkpoint de verificação** realizado antes de avançar para a etapa seguinte.

---

## Prompt 1 — Formulação Matemática e Implementação Computacional

> Atue como um pesquisador de Epidemiologia Computacional. Inicie um projeto simples, claro e reprodutível para a disciplina de Modelagem Matemático-Computacional Aplicada à Epidemiologia (UFRPE), com o título **"Vacinação Canina e Controle de Surtos: Modelagem Compartimental SIR da Propagação da Raiva Urbana"**.
>
> Implemente o **modelo compartimental SIR com vacinação contínua** para uma população urbana fechada de $N = 10.000$ cães ao longo de $180$ dias ($t \in [0, 180]$ dias):
> - $\frac{dS}{dt} = -\beta \frac{SI}{N} - \nu S$
> - $\frac{dI}{dt} = \beta \frac{SI}{N} - \gamma I$
> - $\frac{dR}{dt} = \gamma I + \nu S$
>
> Onde $S(t)$ são cães suscetíveis, $I(t)$ são infectados/transmissores e $R(t)$ reúne óbitos pela doença (letalidade próxima de 100%) e cães imunizados por vacinação. Use $\beta = 0{,}36$/dia, $\gamma = 0{,}20$/dia ($1/\gamma = 5$ dias de período infeccioso médio, logo $R_0 = \beta/\gamma = 1{,}80$) e condições iniciais $I(0) = 10$, $R(0) = 0$ e $S(0) = N - I(0) = 9.990$.
>
> Compare 3 cenários:
> 1. **Cenário Base (Sem vacinação):** $\nu = 0{,}00$/dia.
> 2. **Vacinação Moderada:** $\nu = 0{,}01$/dia.
> 3. **Vacinação Intensiva (Campanha de Bloqueio):** $\nu = 0{,}03$/dia.
>
> Crie apenas:
> - `requirements.txt` (`numpy`, `scipy`, `matplotlib`, `pandas`).
> - `src/sir_raiva.py`: script único e limpo (sem comentários inline) usando `scipy.integrate.solve_ivp` (`RK45`), que calcula pico de infectados, dia do pico, total acumulado de óbitos ($\int_0^{180} \gamma I\,dt$), total vacinado ($\int_0^{180} \nu S\,dt$) e redução percentual frente ao cenário base, salvando em `results/metrics.csv` e gerando 2 figuras em 300 DPI:
>   - `figures/fig1_cenarios.png` (comparação de $I(t)$ nos 3 cenários);
>   - `figures/fig2_sir_base.png` (dinâmica de $S(t), I(t), R(t)$ no Cenário Base).

### Checagem realizada na Etapa 1
- Conferência das equações diferenciais, sinais, unidades (`/dia`) e condições iniciais em `src/sir_raiva.py`.
- Verificação de dependências mínimas em `requirements.txt` e instalação limpa no ambiente Python 3.12.
- Inspeção automatizada confirmando ausência total de comentários inline e de caracteres `#` em `src/sir_raiva.py`.

---

## Prompt 2 — Execução, Auditoria Numérica e Refinamento Visual dos Gráficos

> Execute `python src/sir_raiva.py` no ambiente e audite os resultados obtidos antes de escrever qualquer texto do artigo:
> 1. Confirme se `results/metrics.csv`, `figures/fig1_cenarios.png` e `figures/fig2_sir_base.png` foram gerados sem erros.
> 2. Valide numericamente a conservação populacional máxima $\max_t |S(t) + I(t) + R(t) - N|$ em cada cenário e verifique se o dia do pico no Cenário Base coincide teoricamente com o cruzamento do limiar $S(t)/N = 1/R_0$.
> 3. Confira a resolução (300 DPI) e inspecione visualmente as duas imagens PNG. Caso alguma anotação, seta ou legenda sobreponha uma curva, ajuste as coordenadas em `src/sir_raiva.py`, reexecute e valide visualmente novamente.

### Checagem realizada na Etapa 2
- Execução concluída com código de saída `0` e erro máximo absoluto de conservação populacional de $9{,}095 \times 10^{-12}$ (Base), $5{,}457 \times 10^{-12}$ (Moderada) e $1{,}091 \times 10^{-11}$ (Intensiva).
- Métricas exatas validadas em `results/metrics.csv`:
  - **Cenário Base ($\nu = 0{,}00$/dia):** pico de `1.184,52` cães no dia `40,20`, total acumulado de `7.329,45` óbitos (`0,00` vacinados).
  - **Vacinação Moderada ($\nu = 0{,}01$/dia):** pico de `269,51` cães no dia `40,04` (`-77,25%`), total acumulado de `2.263,21` óbitos (`-69,12%`, `6.638,01` vacinados).
  - **Vacinação Intensiva ($\nu = 0{,}03$/dia):** pico de `39,51` cães no dia `18,93` (`-96,66%`), total acumulado de `244,52` óbitos (`-96,66%`, `9.712,31` vacinados).
- Resolução confirmada em `300 DPI` nas duas figuras (`2028 × 1230` px e `2010 × 1230` px).
- Correção visual aplicada: na primeira renderização, rótulos de pico sobrepunham curvas em `fig1_cenarios.png` e a linha azul $S(t)$ em `fig2_sir_base.png`; as anotações foram reposicionadas em área livre com fundo branco translúcido e revalidadas visualmente.

---

## Prompt 3 — Redação do Artigo Científico em LaTeX e Documentação

> Usando **exclusivamente** os valores reais validados em `results/metrics.csv`, redija o artigo científico e a documentação do repositório:
> - `paper/main.tex`: artigo em **LaTeX** (layout de 2 colunas estilo *Nature Scientific Reports*), em Português do Brasil, com **3 a 4 páginas** (dentro do limite de 2 a 6 páginas), autor `Hivison Santos Silva` — Bacharelado em Sistemas de Informação, Universidade Federal Rural de Pernambuco (UFRPE). Inclua: Resumo e Palavras-chave, Introdução (relevância da raiva urbana em saúde pública, relação com a meta de vacinação canina da OMS e utilidade do código), Métodos (equações SIR, $R_0$, limiar $p_c = 1 - 1/R_0$ e Tabela 1), Resultados (Tabela 2 + Figuras 1 e 2), Discussão/Conclusão e seção **Disponibilidade de Código e Prompt de IA** (com placeholder inicial do repositório GitHub).
> - `paper/references.bib`: 5 referências clássicas e verificáveis (Kermack & McKendrick 1927; Anderson & May 1991; Keeling & Rohani 2008; Hampson et al. 2009; WHO 2018).
> - `README.md`: estrutura do projeto, instruções objetivas de execução, resumo dos resultados e instruções de compilação no Overleaf.

### Checagem realizada na Etapa 3
- Auditoria cruzada automatizada confirmou correspondência exata de todos os valores numéricos entre `results/metrics.csv`, `paper/main.tex` e `README.md`.
- Verificação de sintaxe LaTeX/BibTeX: chaves balanceadas, nenhum ambiente aberto, todas as 5 chaves `\cite{...}` presentes em `paper/references.bib` e resolvidas, e todos os `\ref{...}` apontando para `\label{...}` existentes.
- Inclusão de `\graphicspath` e `\IfFileExists` para compatibilidade tanto com importação pela raiz do repositório no Overleaf quanto por upload direto da pasta `paper/` com `figures/`.

---

## Prompt 4 — Compilação Local do PDF, Auditoria de Diagramação e Publicação no GitHub

> 1. Baixe ou instale o compilador LaTeX portátil `tectonic` (fora da pasta do repositório) e ajuste o preâmbulo de `paper/main.tex` com `\ifPDFTeX` para compilar de forma limpa tanto no Tectonic (XeTeX) quanto no Overleaf (`pdfLaTeX`).
> 2. Substitua o placeholder do repositório pela URL real `https://github.com/FuscaRetratil/sir-raiva-urbana` em `paper/main.tex` e `README.md`.
> 3. Compile `paper/main.tex` gerando `paper/artigo_sir_raiva.pdf`, confirme o número de páginas (entre 2 e 6) e inspecione visualmente todas as páginas renderizadas para corrigir eventuais cortes, sobreposições ou avisos de `Overfull \hbox`.
> 4. Crie `.gitignore` mínimo (mantendo o PDF, `figures/` e `results/` versionados), inicialize o Git na branch `main`, faça commit de todos os arquivos e envie para o GitHub.

### Checagem realizada na Etapa 4
- Compilação realizada com `Tectonic 0.17.0` sem erros, gerando `paper/artigo_sir_raiva.pdf` com **4 páginas** (dentro da faixa exigida de 2 a 6 páginas).
- Inspeção visual detectou corte na última coluna da **Tabela 2** (`Overfull \hbox` de `56.5pt`); o ajuste para `tabular*` com `\footnotesize` e `\tabcolsep=3.5pt` eliminou completamente o aviso e foi confirmado visualmente na página 4.
- Referências `[1]–[5]`, equações `(1)–(6)`, acentuação UTF-8, figuras em 300 DPI e URL real do repositório verificados no PDF final.
- Push concluído e rastreamento remoto confirmado em `https://github.com/FuscaRetratil/sir-raiva-urbana`.

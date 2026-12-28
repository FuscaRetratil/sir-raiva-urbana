# Vacinação Canina e Controle de Surtos: Modelagem Compartimental SIR da Propagação da Raiva Urbana

Projeto desenvolvido para a disciplina de **Modelagem Matemático-Computacional Aplicada à Epidemiologia** — Bacharelado em Sistemas de Informação, **Universidade Federal Rural de Pernambuco (UFRPE)**.

- **Autor:** Hivison Santos Silva
- **Repositório:** [FuscaRetratil/sir-raiva-urbana](https://github.com/FuscaRetratil/sir-raiva-urbana)
- **Modelo:** SIR com vacinação contínua ($N = 10.000$ cães, $t \in [0, 180]$ dias, $\beta = 0{,}36$/dia, $\gamma = 0{,}20$/dia, $R_0 = 1{,}80$, $I(0) = 10$).

## Estrutura do Projeto

```text
.
├── figures/
│   ├── fig1_cenarios.png     # Comparação de I(t) entre os 3 cenários (300 DPI)
│   └── fig2_sir_base.png     # Dinâmica S(t), I(t), R(t) no Cenário Base (300 DPI)
├── paper/
│   ├── artigo_sir_raiva.pdf  # Artigo científico compilado (PDF)
│   ├── main.tex              # Artigo em LaTeX (2 colunas, estilo Scientific Reports)
│   └── references.bib        # Referências bibliográficas verificáveis (BibTeX)
├── results/
│   └── metrics.csv           # Métricas numéricas consolidadas da simulação
├── src/
│   └── sir_raiva.py          # Script único de simulação, métricas e gráficos
├── PROMPT_IA.md              # Sequência de prompts iterativos e etapas de validação
├── README.md                 # Instruções e resumo dos resultados
└── requirements.txt          # Dependências Python
```

## Como Executar

1. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```
2. Execute a simulação:
   ```bash
   python src/sir_raiva.py
   ```
O script gera/atualiza automaticamente:
- `results/metrics.csv`
- `figures/fig1_cenarios.png` (300 DPI)
- `figures/fig2_sir_base.png` (300 DPI)

## Resumo dos Resultados Obtidos

Valores extraídos diretamente da execução de `src/sir_raiva.py` (`results/metrics.csv`):

| Cenário | $\nu$ (/dia) | Pico $I_{\max}$ (cães) | Dia do pico | Óbitos acumulados ($\int \gamma I\,dt$) | Redução de óbitos | Redução do pico | Vacinados acumulados ($\int \nu S\,dt$) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Cenário Base (Sem Vacinação) | 0,00 | 1.184,52 | 40,20 | 7.329,45 | 0,00% (Ref.) | 0,00% (Ref.) | 0,00 |
| Vacinação Moderada | 0,01 | 269,51 | 40,04 | 2.263,21 | 69,12% | 77,25% | 6.638,01 |
| Vacinação Intensiva (Bloqueio) | 0,03 | 39,51 | 18,93 | 244,52 | 96,66% | 96,66% | 9.712,31 |

> Erro máximo absoluto de conservação populacional $|S(t) + I(t) + R(t) - N|$: $9{,}095 \times 10^{-12}$ (Base), $5{,}457 \times 10^{-12}$ (Moderada) e $1{,}091 \times 10^{-11}$ (Intensiva).

### Figuras Geradas

- [fig1_cenarios.png](figures/fig1_cenarios.png): comparação da curva de cães infectados $I(t)$ entre os três cenários.
- [fig2_sir_base.png](figures/fig2_sir_base.png): evolução de $S(t)$, $I(t)$ e $R(t)$ no Cenário Base.

## Compilação do Artigo (Overleaf ou Tectonic)

- **Overleaf (sincronização com o GitHub):** importe [FuscaRetratil/sir-raiva-urbana](https://github.com/FuscaRetratil/sir-raiva-urbana) no Overleaf, defina `paper/main.tex` como documento principal (*Main document*) e compile com `pdfLaTeX`.
- **Overleaf (upload manual em ZIP):** envie o arquivo ZIP contendo `paper/main.tex`, `paper/references.bib` e a pasta `figures/` (o `\graphicspath` e o `\IfFileExists` já suportam ambas as estruturas de diretórios).
- **Localmente com Tectonic:**
  ```bash
  tectonic paper/main.tex
  ```
  O PDF final versionado neste repositório está disponível em [paper/artigo_sir_raiva.pdf](paper/artigo_sir_raiva.pdf).

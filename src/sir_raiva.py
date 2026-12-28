from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.integrate import solve_ivp


POPULATION_TOTAL = 10000.0
SIMULATION_DAYS = 180.0
TIME_POINTS = 18001
INITIAL_INFECTED = 10.0
INITIAL_REMOVED = 0.0
INITIAL_SUSCEPTIBLE = POPULATION_TOTAL - INITIAL_INFECTED
BETA = 0.36
GAMMA = 0.20

SCENARIOS = [
    {
        "cenario": "Cenário Base (Sem Vacinação)",
        "rotulo": "Cenário Base (ν = 0,00/dia)",
        "nu": 0.00,
        "cor": (0.835, 0.369, 0.000),
        "estilo": "-",
    },
    {
        "cenario": "Vacinação Moderada",
        "rotulo": "Vacinação Moderada (ν = 0,01/dia)",
        "nu": 0.01,
        "cor": (0.000, 0.447, 0.698),
        "estilo": "--",
    },
    {
        "cenario": "Vacinação Intensiva (Bloqueio)",
        "rotulo": "Vacinação Intensiva (ν = 0,03/dia)",
        "nu": 0.03,
        "cor": (0.000, 0.620, 0.451),
        "estilo": "-.",
    },
]


def sir_vacinacao(t, y, beta, gamma, nu, n_pop):
    s_val, i_val, _ = y
    forca_infeccao = beta * s_val * i_val / n_pop
    ds_dt = -forca_infeccao - nu * s_val
    di_dt = forca_infeccao - gamma * i_val
    dr_dt = gamma * i_val + nu * s_val
    return [ds_dt, di_dt, dr_dt]


def executar_simulacao(nu, t_eval):
    sol = solve_ivp(
        fun=sir_vacinacao,
        t_span=(0.0, SIMULATION_DAYS),
        y0=[INITIAL_SUSCEPTIBLE, INITIAL_INFECTED, INITIAL_REMOVED],
        t_eval=t_eval,
        args=(BETA, GAMMA, nu, POPULATION_TOTAL),
        method="RK45",
        rtol=1e-9,
        atol=1e-12,
    )
    if not sol.success:
        raise RuntimeError(f"Falha na integração numérica para nu={nu}: {sol.message}")
    return sol.t, sol.y[0], sol.y[1], sol.y[2]


def formatar_br(valor, casas=1):
    texto = f"{valor:,.{casas}f}"
    return texto.replace(",", "X").replace(".", ",").replace("X", ".")


def configurar_estilo_eixos(ax):
    ax.grid(True, linestyle="--", linewidth=0.6, alpha=0.35)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.tick_params(labelsize=9.5)


def gerar_figura_cenarios(resultados, caminho_saida):
    fig, ax = plt.subplots(figsize=(6.8, 4.2), dpi=300)

    anotacoes = [
        {
            "xytext": (58.0, 1135.0),
            "ha": "left",
            "va": "center",
            "texto": "Pico: {pico} cães\n(dia {dia})",
            "rad": 0.0,
        },
        {
            "xytext": (40.0, 445.0),
            "ha": "center",
            "va": "bottom",
            "texto": "Pico: {pico}\n(dia {dia})",
            "rad": 0.0,
        },
        {
            "xytext": (88.0, 195.0),
            "ha": "left",
            "va": "center",
            "texto": "Pico: {pico} cães\n(dia {dia})",
            "rad": 0.08,
        },
    ]

    for idx, item in enumerate(resultados):
        t = item["t"]
        inf = item["I"]
        pico = item["pico_infectados"]
        dia_pico = item["dia_pico"]
        cor = item["cor"]
        estilo = item["estilo"]

        ax.plot(
            t,
            inf,
            color=cor,
            linestyle=estilo,
            linewidth=2.2,
            label=item["rotulo"],
        )
        ax.scatter(
            [dia_pico],
            [pico],
            color=cor,
            s=36,
            zorder=5,
            edgecolors="white",
            linewidths=0.7,
        )

        cfg = anotacoes[idx]
        texto_pico = cfg["texto"].format(
            pico=formatar_br(pico, 1),
            dia=formatar_br(dia_pico, 1),
        )
        ax.annotate(
            texto_pico,
            xy=(dia_pico, pico),
            xytext=cfg["xytext"],
            textcoords="data",
            fontsize=8.1,
            color=cor,
            fontweight="bold",
            ha=cfg["ha"],
            va=cfg["va"],
            bbox={
                "boxstyle": "round,pad=0.2",
                "facecolor": "white",
                "edgecolor": "none",
                "alpha": 0.88,
            },
            arrowprops={
                "arrowstyle": "-",
                "color": cor,
                "lw": 0.9,
                "alpha": 0.75,
                "connectionstyle": f"arc3,rad={cfg['rad']}",
            },
        )

    ax.set_xlim(0.0, SIMULATION_DAYS)
    ax.set_ylim(0.0, max(r["pico_infectados"] for r in resultados) * 1.15)
    ax.set_xlabel("Tempo (dias)", fontsize=10.5)
    ax.set_ylabel("Cães infectados, I(t)", fontsize=10.5)
    ax.set_title(
        "Comparação da Curva de Cães Infectados entre Cenários de Vacinação",
        fontsize=11.0,
        fontweight="bold",
        pad=10,
    )
    ax.legend(frameon=True, facecolor="white", edgecolor="none", framealpha=0.9, fontsize=8.8, loc="upper right")
    configurar_estilo_eixos(ax)
    fig.tight_layout()
    fig.savefig(caminho_saida, dpi=300, bbox_inches="tight")
    plt.close(fig)


def gerar_figura_sir_base(resultado_base, caminho_saida):
    fig, ax = plt.subplots(figsize=(6.8, 4.2), dpi=300)

    t = resultado_base["t"]
    ax.plot(
        t,
        resultado_base["S"],
        color=(0.000, 0.447, 0.698),
        linewidth=2.2,
        label="Suscetíveis, S(t)",
    )
    ax.plot(
        t,
        resultado_base["I"],
        color=(0.835, 0.369, 0.000),
        linewidth=2.2,
        label="Infectados, I(t)",
    )
    ax.plot(
        t,
        resultado_base["R"],
        color=(0.000, 0.620, 0.451),
        linewidth=2.2,
        label="Removidos / Óbitos, R(t)",
    )

    dia_pico = resultado_base["dia_pico"]
    pico = resultado_base["pico_infectados"]
    ax.axvline(dia_pico, color=(0.5, 0.5, 0.5), linestyle=":", linewidth=1.1, alpha=0.8)
    ax.scatter(
        [dia_pico],
        [pico],
        color=(0.835, 0.369, 0.000),
        s=36,
        zorder=5,
        edgecolors="white",
        linewidths=0.7,
    )
    ax.annotate(
        f"Pico de I(t): {formatar_br(pico, 1)} cães\n(dia {formatar_br(dia_pico, 1)})",
        xy=(dia_pico, pico),
        xytext=(58.0, 1450.0),
        textcoords="data",
        fontsize=8.3,
        color=(0.835, 0.369, 0.000),
        fontweight="bold",
        ha="left",
        va="center",
        bbox={
            "boxstyle": "round,pad=0.2",
            "facecolor": "white",
            "edgecolor": "none",
            "alpha": 0.88,
        },
        arrowprops={
            "arrowstyle": "-",
            "color": (0.835, 0.369, 0.000),
            "lw": 0.9,
            "alpha": 0.75,
        },
    )

    ax.set_xlim(0.0, SIMULATION_DAYS)
    ax.set_ylim(0.0, POPULATION_TOTAL * 1.03)
    ax.set_xlabel("Tempo (dias)", fontsize=10.5)
    ax.set_ylabel("Número de cães", fontsize=10.5)
    ax.set_title(
        "Dinâmica SIR no Cenário Base (Sem Vacinação, R₀ = 1,80)",
        fontsize=11.0,
        fontweight="bold",
        pad=10,
    )
    ax.legend(frameon=True, facecolor="white", edgecolor="none", framealpha=0.9, fontsize=9.0, loc="center right")
    configurar_estilo_eixos(ax)
    fig.tight_layout()
    fig.savefig(caminho_saida, dpi=300, bbox_inches="tight")
    plt.close(fig)


def main():
    base_dir = Path(__file__).resolve().parent.parent
    results_dir = base_dir / "results"
    figures_dir = base_dir / "figures"
    results_dir.mkdir(parents=True, exist_ok=True)
    figures_dir.mkdir(parents=True, exist_ok=True)

    t_eval = np.linspace(0.0, SIMULATION_DAYS, TIME_POINTS)
    r0_valor = BETA / GAMMA
    resultados = []

    for cfg in SCENARIOS:
        t, s_arr, i_arr, r_arr = executar_simulacao(cfg["nu"], t_eval)
        idx_pico = int(np.argmax(i_arr))
        pico_inf = float(i_arr[idx_pico])
        dia_pico = float(t[idx_pico])
        total_obitos = float(np.trapezoid(GAMMA * i_arr, t))
        total_vacinados = float(np.trapezoid(cfg["nu"] * s_arr, t))
        s_final = float(s_arr[-1])
        i_final = float(i_arr[-1])
        r_final = float(r_arr[-1])
        erro_conservacao = float(np.max(np.abs((s_arr + i_arr + r_arr) - POPULATION_TOTAL)))

        resultados.append(
            {
                "cenario": cfg["cenario"],
                "rotulo": cfg["rotulo"],
                "cor": cfg["cor"],
                "estilo": cfg["estilo"],
                "beta": BETA,
                "gamma": GAMMA,
                "r0": r0_valor,
                "nu": cfg["nu"],
                "t": t,
                "S": s_arr,
                "I": i_arr,
                "R": r_arr,
                "pico_infectados": pico_inf,
                "dia_pico": dia_pico,
                "total_infectados_obitos": total_obitos,
                "total_vacinados": total_vacinados,
                "suscetiveis_finais": s_final,
                "infectados_finais": i_final,
                "removidos_finais": r_final,
                "erro_conservacao": erro_conservacao,
            }
        )

    base_obitos = resultados[0]["total_infectados_obitos"]
    base_pico = resultados[0]["pico_infectados"]

    linhas_csv = []
    for item in resultados:
        reducao_obitos_pct = (base_obitos - item["total_infectados_obitos"]) / base_obitos * 100.0
        reducao_pico_pct = (base_pico - item["pico_infectados"]) / base_pico * 100.0
        linhas_csv.append(
            {
                "cenario": item["cenario"],
                "beta": round(item["beta"], 4),
                "gamma": round(item["gamma"], 4),
                "R0": round(item["r0"], 4),
                "nu": round(item["nu"], 4),
                "pico_infectados": round(item["pico_infectados"], 2),
                "dia_pico": round(item["dia_pico"], 2),
                "total_infectados_obitos": round(item["total_infectados_obitos"], 2),
                "reducao_obitos_pct": round(reducao_obitos_pct, 2),
                "reducao_pico_pct": round(reducao_pico_pct, 2),
                "total_vacinados": round(item["total_vacinados"], 2),
                "suscetiveis_finais": round(item["suscetiveis_finais"], 2),
                "infectados_finais": round(item["infectados_finais"], 4),
                "removidos_finais": round(item["removidos_finais"], 2),
                "erro_conservacao": f"{item['erro_conservacao']:.3e}",
            }
        )

    df = pd.DataFrame(linhas_csv)
    caminho_csv = results_dir / "metrics.csv"
    df.to_csv(caminho_csv, index=False, encoding="utf-8")

    caminho_fig1 = figures_dir / "fig1_cenarios.png"
    caminho_fig2 = figures_dir / "fig2_sir_base.png"
    gerar_figura_cenarios(resultados, caminho_fig1)
    gerar_figura_sir_base(resultados[0], caminho_fig2)

    print("Simulação concluída com sucesso.")
    print(df.to_string(index=False))
    print(f"\nArquivos gerados:\n- {caminho_csv}\n- {caminho_fig1}\n- {caminho_fig2}")


if __name__ == "__main__":
    main()

"""Wykresy do sekcji 4.5 (Rys. 4.4 i Rys. 4.5): scenariusze trendowe dla Polski.

Uruchomienie:  .venv\\Scripts\\python.exe Rozdzial_4\\kod_rysunkow\\rys_4_4_4_5_scenariusze.py
Wynik:         Rozdzial_4\\rysunki\\Rys_4_4_sciezki_wejsciowe.png, Rys_4_5_udzial_ev_scenariusze.png

Dane: prognoza_scenariusze_wejsciowe_ev_2026_2040.csv oraz panele w 10_nowy_model.
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.optimize import curve_fit

KATALOG = Path(__file__).resolve().parents[2]
MODEL = KATALOG / "Magisterka_Uporzadkowana" / "10_nowy_model"
PANEL = MODEL / "dane_przetworzone" / "panele_analityczne" / "panel_analityczny_podstawowy.csv"
LADOWARKI = MODEL / "dane_przetworzone" / "tabele_panelowe" / "tabela_ladowarki_panel.csv"
SCENARIUSZE = MODEL / "wyniki" / "wyniki_modelu" / "prognoza_scenariusze_wejsciowe_ev_2026_2040.csv"
WYJ_WEJSCIA = KATALOG / "Rozdzial_4" / "rysunki" / "Rys_4_4_sciezki_wejsciowe.png"
WYJ_UDZIAL = KATALOG / "Rozdzial_4" / "rysunki" / "Rys_4_5_udzial_ev_scenariusze.png"

KOLORY = {"ostrozny": "#d97706", "bazowy": "#176b87", "przyspieszony": "#15803d"}
ETYKIETY = {"ostrozny": "Ostrożny", "bazowy": "Bazowy", "przyspieszony": "Przyspieszony"}
SZARY = "#374151"


def logistyczna(rok, k, r, t0):
    return k / (1 + np.exp(-r * (rok - t0)))


def GRUPY(scen):
    return [(n, scen[scen["scenariusz"] == n]) for n in KOLORY]


def styl(ax):
    ax.grid(axis="y", linestyle=":", alpha=0.55)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)


def main() -> None:
    panel = pd.read_csv(PANEL)
    pl = panel[panel["panstwo"] == "Polska"]
    pkb = pl.dropna(subset=["pkb_per_capita_pps"]).query("rok >= 2008")
    ev = pl.dropna(subset=["procent_ev_w_nowych_rejestracjach"]).query("rok >= 2020")
    lad = pd.read_csv(LADOWARKI)
    lad = lad[lad["panstwo"] == "Polska"].dropna(subset=["punkty_ladowania_na_100_tys_mieszkancow"])
    lad = lad.query("2020 <= rok <= 2025")
    scen = pd.read_csv(SCENARIUSZE)

    par, _ = curve_fit(
        logistyczna, lad["rok"], lad["punkty_ladowania_na_100_tys_mieszkancow"],
        p0=[300, 0.5, 2028], bounds=([50, 0.01, 2010], [10_000, 3, 2050]), maxfev=100_000,
    )
    pkb25 = float(pkb.loc[pkb["rok"] == 2025, "pkb_per_capita_pps"].iloc[0])
    lad25 = float(lad.loc[lad["rok"] == 2025, "punkty_ladowania_na_100_tys_mieszkancow"].iloc[0])
    ev25 = float(ev.loc[ev["rok"] == 2025, "procent_ev_w_nowych_rejestracjach"].iloc[0])

    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    axes[0].plot(pkb["rok"], pkb["pkb_per_capita_pps"] / 1000, "o-", color=SZARY, lw=2, ms=4, label="Dane historyczne")
    axes[1].plot(lad["rok"], lad["punkty_ladowania_na_100_tys_mieszkancow"], "o-", color=SZARY, lw=2, ms=4, label="Dane historyczne")
    lata = np.arange(2020, 2041)
    axes[1].plot(lata, logistyczna(lata, *par), ":", color="#6b7280", lw=1.6, label="Krzywa logistyczna (dopasowanie)")
    for nazwa, g in GRUPY(scen):
        axes[0].plot(np.r_[2025, g["rok"]], np.r_[pkb25, g["pkb_per_capita_pps"]] / 1000,
                     "-", color=KOLORY[nazwa], lw=2.2, label=ETYKIETY[nazwa])
        axes[1].plot(np.r_[2025, g["rok"]], np.r_[lad25, g["punkty_ladowania_na_100_tys_mieszkancow"]],
                     "-", color=KOLORY[nazwa], lw=2.2, label=ETYKIETY[nazwa])
    axes[0].set_ylabel("PKB per capita (tys. PPS)")
    axes[1].set_ylabel("Punkty ładowania na 100 tys. mieszkańców")
    axes[0].set_xticks(range(2008, 2041, 4))
    axes[1].set_xticks(range(2020, 2041, 4))
    for ax in axes:
        ax.set_xlabel("Rok")
        styl(ax)
    axes[0].legend(loc="upper left")
    axes[1].legend(loc="upper left", fontsize=9)
    fig.tight_layout()
    fig.savefig(WYJ_WEJSCIA, dpi=220, facecolor="white")
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(8, 5.2))
    ax.plot(ev["rok"], ev["procent_ev_w_nowych_rejestracjach"], "o-", color=SZARY, lw=2, ms=4, label="Dane historyczne")
    for nazwa, g in GRUPY(scen):
        ax.plot(np.r_[2025, g["rok"]], np.r_[ev25, g["prognozowany_udzial_ev_procent"]],
                "-", color=KOLORY[nazwa], lw=2.2, label=ETYKIETY[nazwa])
        ost = g.sort_values("rok").iloc[-1]
        ax.annotate(f"{ost['prognozowany_udzial_ev_procent']:.1f}%", (2040, ost["prognozowany_udzial_ev_procent"]),
                    textcoords="offset points", xytext=(4, -3), fontsize=9, color=KOLORY[nazwa])
    ax.set_xlabel("Rok")
    ax.set_ylabel("Udział EV w nowych rejestracjach (%)")
    ax.set_xlim(2020, 2041.8)
    ax.set_ylim(0, 60)
    ax.set_xticks(range(2020, 2041, 2))
    styl(ax)
    ax.legend(loc="upper left")
    fig.tight_layout()
    fig.savefig(WYJ_UDZIAL, dpi=220, facecolor="white")
    print("Zapisano:", WYJ_WEJSCIA, WYJ_UDZIAL, "| parametry:", np.round(par, 4))


if __name__ == "__main__":
    main()

"""Wykres do sekcji 3.2 (Rys. 3.1): liczba samochodów elektrycznych (BEV i PHEV) w Polsce,
stan faktyczny oraz cele i scenariusze z dokumentów rządowych.

Uruchomienie:  .venv\\Scripts\\python.exe Rozdzial_3\\kod_rysunkow\\rys_3_1_cele_i_scenariusze.py
Wynik:         Rozdzial_3\\rysunki\\Rys_3_1_cele_i_scenariusze.png

Wartości dokumentów wpisano ręcznie (źródła w komentarzach); stan faktyczny pochodzi z panelu EAFO.
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

KATALOG = Path(__file__).resolve().parents[2]
PANEL = (
    KATALOG / "Magisterka_Uporzadkowana" / "10_nowy_model" / "dane_przetworzone"
    / "tabele_panelowe" / "tabela_samochody_panel.csv"
)
WYJSCIE = KATALOG / "Rozdzial_3" / "rysunki" / "Rys_3_1_cele_i_scenariusze.png"

LATA = [2025, 2030, 2035, 2040]
# KPEiK, Załącznik 3, tab. 2.25 (WAM) i 2.26 (WEM): samochody osobowe elektryczne, tys. szt.
WEM = [243.0, 870.0, 1726.0, 3013.0]
WAM = [209.0, 803.0, 1995.0, 4257.0]
# Krajowe ramy polityki (M.P. 2025 poz. 1128), tab. 10: samochody osobowe BEV+PHEV
KRAJOWE_RAMY = {2025: 363483, 2030: 1483666}
# Plan Rozwoju Elektromobilności (2016): 1 mln pojazdów elektrycznych w 2025 r.
PLAN_2016 = {2025: 1_000_000}
SZARY = "#374151"


def main() -> None:
    panel = pd.read_csv(PANEL)
    pl = panel[(panel["panstwo"] == "Polska") & panel["rok"].between(2019, 2025)]
    pl = pl.dropna(subset=["liczba_ev_we_flocie"])

    fig, ax = plt.subplots(figsize=(8.5, 5.2))
    ax.plot(pl["rok"], pl["liczba_ev_we_flocie"] / 1e6, "o-", color=SZARY, lw=2, ms=4,
            label="Stan faktyczny (EAFO)")
    ax.plot(LATA, [v / 1e3 for v in WEM], "s--", color="#176b87", lw=2, ms=5, label="KPEiK: scenariusz WEM")
    ax.plot(LATA, [v / 1e3 for v in WAM], "^--", color="#15803d", lw=2, ms=5, label="KPEiK: scenariusz WAM")
    ax.scatter(list(KRAJOWE_RAMY), [v / 1e6 for v in KRAJOWE_RAMY.values()], marker="D", s=60,
               color="#b91c1c", zorder=4, label="Krajowe ramy (2025)")
    ax.scatter(list(PLAN_2016), [v / 1e6 for v in PLAN_2016.values()], marker="*", s=160,
               color="#d97706", zorder=4, label="Plan Rozwoju Elektromobilności (2016)")
    ax.annotate("4,26 mln", (2040, WAM[-1] / 1e3), textcoords="offset points", xytext=(4, -3), fontsize=9, color="#15803d")
    ax.annotate("3,01 mln", (2040, WEM[-1] / 1e3), textcoords="offset points", xytext=(4, -3), fontsize=9, color="#176b87")
    ax.set_xlabel("Rok")
    ax.set_ylabel("Samochody osobowe elektryczne (mln)")
    ax.set_xlim(2019, 2042.8)
    ax.set_ylim(0, 4.6)
    ax.set_xticks(range(2019, 2041, 3))
    ax.grid(axis="y", linestyle=":", alpha=0.55)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(loc="upper left", fontsize=9)
    fig.tight_layout()
    fig.savefig(WYJSCIE, dpi=220, facecolor="white")
    print("Zapisano:", WYJSCIE)


if __name__ == "__main__":
    main()

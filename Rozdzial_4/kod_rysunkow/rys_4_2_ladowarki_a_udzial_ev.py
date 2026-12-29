"""Wykres do sekcji 4.2 (Rys. 4.2): ładowarki a udział EV w 2025 r.

Uruchomienie:  .venv\\Scripts\\python.exe Rozdzial_4\\kod_rysunkow\\rys_4_2_ladowarki_a_udzial_ev.py
Wynik:         Rozdzial_4\\rysunki\\Rys_4_2_ladowarki_a_udzial_ev.png

Dane: panel analityczny rozszerzony (jeden punkt = jedno państwo, rok 2025).
Aby podpisać inne państwa, edytuj listę PODPISY.
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

KATALOG = Path(__file__).resolve().parents[2]
PANEL = (
    KATALOG
    / "Magisterka_Uporzadkowana"
    / "10_nowy_model"
    / "dane_przetworzone"
    / "panele_analityczne"
    / "panel_analityczny_rozszerzony.csv"
)
WYJSCIE = KATALOG / "Rozdzial_4" / "rysunki" / "Rys_4_2_ladowarki_a_udzial_ev.png"
ROK = 2025
PODPISY = ["Norwegia", "Holandia", "Dania", "Niemcy", "Malta"]
KOLUMNY = [
    "panstwo",
    "procent_ev_w_nowych_rejestracjach",
    "punkty_ladowania_na_100_tys_mieszkancow",
]


def main() -> None:
    panel = pd.read_csv(PANEL)
    dane = panel.loc[panel["rok"] == ROK, KOLUMNY].dropna()
    polska = dane[dane["panstwo"] == "Polska"]
    inne = dane[dane["panstwo"] != "Polska"]

    fig, ax = plt.subplots(figsize=(8, 5.5))
    ax.scatter(
        inne["punkty_ladowania_na_100_tys_mieszkancow"],
        inne["procent_ev_w_nowych_rejestracjach"],
        s=45, color="#64748b", alpha=0.85, label="Pozostałe państwa",
    )
    ax.scatter(
        polska["punkty_ladowania_na_100_tys_mieszkancow"],
        polska["procent_ev_w_nowych_rejestracjach"],
        s=90, color="#d97706", edgecolor="#92400e", zorder=3, label="Polska",
    )
    for _, w in dane[dane["panstwo"].isin(PODPISY + ["Polska"])].iterrows():
        ax.annotate(
            w["panstwo"],
            (w["punkty_ladowania_na_100_tys_mieszkancow"], w["procent_ev_w_nowych_rejestracjach"]),
            textcoords="offset points", xytext=(6, 5), fontsize=9,
        )
    ax.set_xscale("log")
    ax.set_xlabel("Publiczne punkty ładowania na 100 tys. mieszkańców (skala logarytmiczna)")
    ax.set_ylabel("Udział EV w nowych rejestracjach (%)")
    ax.set_ylim(0, 100)
    ax.grid(linestyle=":", alpha=0.55)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(loc="upper left")
    fig.tight_layout()
    fig.savefig(WYJSCIE, dpi=220, facecolor="white")
    print(f"Zapisano: {WYJSCIE} (państw: {len(dane)})")


if __name__ == "__main__":
    main()

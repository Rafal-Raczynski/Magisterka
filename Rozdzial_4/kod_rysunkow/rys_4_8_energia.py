"""Wykres do sekcji 4.7 (Rys. 4.8): roczne zapotrzebowanie na energię elektryczną przez flotę EV.

Uruchomienie:  .venv\\Scripts\\python.exe Rozdzial_4\\kod_rysunkow\\rys_4_8_energia.py
Wynik:         Rozdzial_4\\rysunki\\Rys_4_8_energia_ev.png
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

KATALOG = Path(__file__).resolve().parents[2]
DANE = (
    KATALOG / "Magisterka_Uporzadkowana" / "10_nowy_model" / "wyniki" / "wyniki_modelu"
    / "prognoza_scenariusze_wejsciowe_flota_energia_ev_2025_2040.csv"
)
WYJSCIE = KATALOG / "Rozdzial_4" / "rysunki" / "Rys_4_8_energia_ev.png"
KOLORY = {"ostrozny": "#d97706", "bazowy": "#176b87", "przyspieszony": "#15803d"}
ETYKIETY = {"ostrozny": "Ostrożny", "bazowy": "Bazowy", "przyspieszony": "Przyspieszony"}


def main() -> None:
    d = pd.read_csv(DANE)
    fig, ax = plt.subplots(figsize=(8.5, 5.2))
    for nazwa in ("ostrozny", "bazowy", "przyspieszony"):
        g = d[d["scenariusz"] == nazwa].sort_values("rok")
        ax.plot(g["rok"], g["szacowane_zuzycie_energii_ev_twh_rocznie"], "-", lw=2.2,
                color=KOLORY[nazwa], label=ETYKIETY[nazwa])
        ost = g.iloc[-1]["szacowane_zuzycie_energii_ev_twh_rocznie"]
        ax.annotate(f"{ost:.1f} TWh".replace(".", ","), (2040, ost), textcoords="offset points",
                    xytext=(4, -3), fontsize=9, color=KOLORY[nazwa])
    ax.set_xlabel("Rok")
    ax.set_ylabel("Roczne zapotrzebowanie na energię (TWh)")
    ax.set_xlim(2025, 2042.6)
    ax.set_ylim(0, 14)
    ax.set_xticks(range(2025, 2041, 3))
    ax.grid(axis="y", linestyle=":", alpha=0.55)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(loc="upper left")
    fig.tight_layout()
    fig.savefig(WYJSCIE, dpi=220, facecolor="white")
    print("Zapisano:", WYJSCIE)


if __name__ == "__main__":
    main()

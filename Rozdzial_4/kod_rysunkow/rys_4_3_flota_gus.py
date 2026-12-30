"""Wykres do sekcji 4.2 (Rys. 4.3): flota samochodów osobowych w Polsce wg GUS, 1999-2025.

Uruchomienie:  .venv\\Scripts\\python.exe Rozdzial_4\\kod_rysunkow\\rys_4_3_flota_gus.py
Wynik:         Rozdzial_4\\rysunki\\Rys_4_3_flota_gus.png
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

KATALOG = Path(__file__).resolve().parents[2]
GUS = (
    KATALOG / "Magisterka_Uporzadkowana" / "10_nowy_model" / "dane_surowe"
    / "rejestracje_i_flota" / "BDL_32561_samochody_osobowe_Polska_1999_2025_pobrano_20261230.csv"
)
WYJSCIE = KATALOG / "Rozdzial_4" / "rysunki" / "Rys_4_3_flota_gus.png"
SZARY, POMARANCZ = "#475569", "#d97706"


def main() -> None:
    gus = pd.read_csv(GUS, sep=";")
    kolumny = [c for c in gus.columns if c.startswith("samochody osobowe;")]
    flota = pd.Series(
        {int(c.split(";")[1]): float(gus.loc[0, c]) for c in kolumny}
    ).sort_index() / 1e6

    spadek = flota[2024] - flota[2023]
    spadek_proc = spadek / flota[2023] * 100

    fig, ax = plt.subplots(figsize=(9, 5.2))
    przed = flota.loc[:2023]
    ax.plot(przed.index, przed.values, "o-", color=SZARY, linewidth=2.2, markersize=5)
    ax.plot([2023, 2024], flota.loc[[2023, 2024]].values, "o-", color=POMARANCZ,
            linewidth=2.6, markersize=6)
    ax.plot([2024, 2025], flota.loc[[2024, 2025]].values, "o-", color=SZARY, linewidth=2.2, markersize=5)
    ax.axvspan(2023.5, 2024.5, color=POMARANCZ, alpha=0.08)

    def mln(v: float) -> str:
        return f"{v:.2f} mln".replace(".", ",")

    ax.annotate(mln(flota[2023]), (2023, flota[2023]), textcoords="offset points",
                xytext=(-8, 8), ha="right", fontsize=10, color=SZARY)
    ax.annotate(mln(flota[2024]), (2024, flota[2024]), textcoords="offset points",
                xytext=(0, -18), ha="center", fontsize=10, color=POMARANCZ, fontweight="bold")
    ax.annotate(mln(flota[2025]), (2025, flota[2025]), textcoords="offset points",
                xytext=(0, 9), ha="center", fontsize=10, color=SZARY, fontweight="bold")
    ax.annotate(
        f"Czyszczenie rejestru CEPiK\n(10 czerwca 2024)\n−{abs(spadek):.2f} mln (−{abs(spadek_proc):.1f}%)".replace(".", ","),
        xy=(2023.45, (flota[2023] + flota[2024]) / 2), xytext=(2012.6, 15.0),
        fontsize=10, color=POMARANCZ, ha="left", va="center",
        arrowprops=dict(arrowstyle="-|>", color=POMARANCZ, linewidth=1.4),
    )
    ax.annotate(mln(flota[1999]), (1999, flota[1999]),
                textcoords="offset points", xytext=(2, -17), fontsize=10, color=SZARY)

    ax.set_ylim(0, 30)
    ax.set_xlim(1998.3, 2026)
    ax.set_xticks(range(2000, 2026, 4))
    ax.set_ylabel("Samochody osobowe (mln)")
    ax.set_xlabel("Rok")
    ax.yaxis.set_major_formatter(lambda v, _: f"{v:.0f}")
    ax.grid(axis="y", linestyle=":", alpha=0.55)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    fig.tight_layout()
    fig.savefig(WYJSCIE, dpi=220, facecolor="white")
    print(f"Zapisano: {WYJSCIE} | 2023: {flota[2023]:.4f}, 2024: {flota[2024]:.4f}, 2025: {flota[2025]:.4f}, zmiana 2024: {spadek:.4f} ({spadek_proc:.2f}%)")


if __name__ == "__main__":
    main()

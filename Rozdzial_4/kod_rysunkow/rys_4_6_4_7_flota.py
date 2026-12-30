"""Wykresy do sekcji 4.6 (Rys. 4.6 i Rys. 4.7): flota całkowita i flota EV w Polsce.

Uruchomienie:  .venv\\Scripts\\python.exe Rozdzial_4\\kod_rysunkow\\rys_4_6_4_7_flota.py
Wynik:         Rozdzial_4\\rysunki\\Rys_4_6_flota_calkowita.png, Rys_4_7_flota_ev.png
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

KATALOG = Path(__file__).resolve().parents[2]
MODEL = KATALOG / "Magisterka_Uporzadkowana" / "10_nowy_model"
GUS = MODEL / "dane_surowe" / "rejestracje_i_flota" / "BDL_32561_samochody_osobowe_Polska_1999_2025_pobrano_20261230.csv"
WYNIKI = MODEL / "wyniki" / "wyniki_modelu"
FLOTA_CALK = WYNIKI / "prognoza_calkowitej_flota_samochodow_2025_2040.csv"
FLOTA_EV = WYNIKI / "prognoza_scenariusze_wejsciowe_flota_energia_ev_2025_2040.csv"
SAMOCHODY = MODEL / "dane_przetworzone" / "tabele_panelowe" / "tabela_samochody_panel.csv"
WYJ_CALK = KATALOG / "Rozdzial_4" / "rysunki" / "Rys_4_6_flota_calkowita.png"
WYJ_EV = KATALOG / "Rozdzial_4" / "rysunki" / "Rys_4_7_flota_ev.png"

KOLORY = {"ostrozny": "#d97706", "bazowy": "#176b87", "przyspieszony": "#15803d"}
ETYKIETY = {"ostrozny": "Ostrożny", "bazowy": "Bazowy", "przyspieszony": "Przyspieszony"}
SZARY = "#374151"


def styl(ax):
    ax.grid(axis="y", linestyle=":", alpha=0.55)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)


def main() -> None:
    gus = pd.read_csv(GUS, sep=";")
    kol = [c for c in gus.columns if c.startswith("samochody osobowe;")]
    hist = pd.Series({int(c.split(";")[1]): float(gus.loc[0, c]) for c in kol}).sort_index()
    hist = hist.loc[2010:2025] / 1e6
    calk = pd.read_csv(FLOTA_CALK).set_index("rok")
    flota = calk["szacowana_calkowita_flota_samochodow_osobowych"] / 1e6
    flota = flota.loc[2025:]
    stale = hist[2025] + calk.loc[2025, "szacowane_wszystkie_nowe_rejestracje"] / 1e6 * (flota.index - 2025)
    stale = pd.Series(np.asarray(stale), index=flota.index)

    fig, ax = plt.subplots(figsize=(8.5, 5.2))
    ax.plot(hist.index, hist.values, "o-", color=SZARY, lw=2, ms=4, label="Dane historyczne (GUS)")
    ax.plot(flota.index, flota.values, "-", color="#176b87", lw=2.4, label="Prognoza: trend liniowy rejestracji")
    ax.plot(stale.index, stale.values, "--", color="#6b7280", lw=1.6, label="Wariant: stałe rejestracje (547 tys. rocznie)")
    ax.annotate(f"{flota[2040]:.1f} mln".replace(".", ","), (2040, flota[2040]), textcoords="offset points",
                xytext=(4, -3), fontsize=9, color="#176b87")
    ax.annotate(f"{stale[2040]:.1f} mln".replace(".", ","), (2040, stale[2040]), textcoords="offset points",
                xytext=(4, -3), fontsize=9, color="#6b7280")
    ax.set_xlabel("Rok")
    ax.set_ylabel("Samochody osobowe (mln)")
    ax.set_xlim(2010, 2042.5)
    ax.set_ylim(15, 40)
    ax.set_xticks(range(2010, 2041, 4))
    styl(ax)
    ax.legend(loc="upper left", fontsize=9)
    fig.tight_layout()
    fig.savefig(WYJ_CALK, dpi=220, facecolor="white")
    plt.close(fig)

    s = pd.read_csv(SAMOCHODY)
    ev_hist = s[(s["panstwo"] == "Polska") & s["rok"].between(2019, 2025)].set_index("rok")["liczba_ev_we_flocie"] / 1e6
    ev = pd.read_csv(FLOTA_EV)
    fig, ax = plt.subplots(figsize=(8.5, 5.2))
    ax.plot(ev_hist.index, ev_hist.values, "o-", color=SZARY, lw=2, ms=4, label="Dane historyczne (EAFO)")
    for nazwa in ("ostrozny", "bazowy", "przyspieszony"):
        g = ev[ev["scenariusz"] == nazwa].sort_values("rok")
        ax.plot(g["rok"], g["szacowana_flota_ev"] / 1e6, "-", color=KOLORY[nazwa], lw=2.2, label=ETYKIETY[nazwa])
        ost = g.iloc[-1]
        ax.annotate(f"{ost['szacowana_flota_ev'] / 1e6:.2f} mln".replace(".", ","), (2040, ost["szacowana_flota_ev"] / 1e6),
                    textcoords="offset points", xytext=(4, -3), fontsize=9, color=KOLORY[nazwa])
    ax.set_xlabel("Rok")
    ax.set_ylabel("Flota EV (BEV + PHEV, mln)")
    ax.set_xlim(2019, 2042.8)
    ax.set_ylim(0, 4.6)
    ax.set_xticks(range(2019, 2041, 3))
    styl(ax)
    ax.legend(loc="upper left")
    fig.tight_layout()
    fig.savefig(WYJ_EV, dpi=220, facecolor="white")
    print("Zapisano:", WYJ_CALK, WYJ_EV)


if __name__ == "__main__":
    main()

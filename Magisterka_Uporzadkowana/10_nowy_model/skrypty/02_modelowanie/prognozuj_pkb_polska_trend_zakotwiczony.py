from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


KATALOG_PROJEKTU = Path(__file__).resolve().parents[2]
PLIK_PANELU = (
    KATALOG_PROJEKTU
    / "dane_przetworzone"
    / "panele_analityczne"
    / "panel_analityczny_podstawowy.csv"
)
KATALOG_ARCHIWUM = KATALOG_PROJEKTU / "wyniki" / "archiwum" / "starsze_scenariusze"
KATALOG_WYNIKOW = KATALOG_ARCHIWUM / "wyniki_modelu"
KATALOG_WYKRESOW = KATALOG_ARCHIWUM / "wykresy"
PLIK_WYNIKOWY = (
    KATALOG_WYNIKOW
    / "prognoza_pkb_polska_trend_zakotwiczony_2026_2040.csv"
)
PLIK_WYKRESU = (
    KATALOG_WYKRESOW
    / "prognoza_pkb_polska_trend_zakotwiczony_2008_2040.png"
)


def main() -> None:
    panel = pd.read_csv(PLIK_PANELU)
    historia = panel.loc[panel["panstwo"] == "Polska"].dropna(
        subset=["rok", "pkb_per_capita_pps"]
    ).sort_values("rok")
    lata_historyczne = historia["rok"].to_numpy(dtype=float)
    wartosci_historyczne = historia["pkb_per_capita_pps"].to_numpy(dtype=float)
    nachylenie, wyraz_wolny = np.polyfit(lata_historyczne, wartosci_historyczne, 1)
    rok_bazowy = int(lata_historyczne[-1])
    pkb_bazowe = float(wartosci_historyczne[-1])
    lata_prognozy = np.arange(rok_bazowy + 1, 2041)
    prognoza_surowa = wyraz_wolny + nachylenie * lata_prognozy
    prognoza_zakotwiczona = pkb_bazowe + nachylenie * (lata_prognozy - rok_bazowy)

    wynik = pd.DataFrame(
        {
            "rok": lata_prognozy,
            "pkb_per_capita_pps_trend_surowy": prognoza_surowa,
            "pkb_per_capita_pps_trend_zakotwiczony": prognoza_zakotwiczona,
        }
    )
    KATALOG_WYNIKOW.mkdir(parents=True, exist_ok=True)
    KATALOG_WYKRESOW.mkdir(parents=True, exist_ok=True)
    wynik.to_csv(PLIK_WYNIKOWY, index=False, encoding="utf-8-sig")

    dopasowanie = wyraz_wolny + nachylenie * lata_historyczne
    sse = np.sum((wartosci_historyczne - dopasowanie) ** 2)
    sst = np.sum((wartosci_historyczne - wartosci_historyczne.mean()) ** 2)
    r2 = 1 - sse / sst

    fig, ax = plt.subplots(figsize=(12, 7))
    ax.plot(
        lata_historyczne,
        wartosci_historyczne,
        "o-",
        color="#374151",
        linewidth=2.2,
        label="Dane historyczne",
    )
    ax.plot(
        lata_historyczne,
        dopasowanie,
        linestyle=":",
        color="#94a3b8",
        linewidth=1.8,
        label="Trend liniowy 2008–2025",
    )
    ax.plot(
        np.r_[rok_bazowy, lata_prognozy],
        np.r_[pkb_bazowe, prognoza_zakotwiczona],
        "o-",
        color="#176b87",
        linewidth=2.5,
        label="Prognoza zakotwiczona w 2025 r.",
    )
    ax.plot(
        lata_prognozy,
        prognoza_surowa,
        "--",
        color="#d97706",
        linewidth=2,
        label="Surowe przedłużenie trendu",
    )
    ax.axvline(rok_bazowy + 0.5, color="#7c3aed", linestyle="--", linewidth=1.4)
    ax.set_title("PKB per capita Polski w PPS: trend i projekcja")
    ax.set_xlabel("Rok")
    ax.set_ylabel("PPS na mieszkańca")
    ax.set_xlim(int(lata_historyczne.min()), 2040.5)
    ax.set_xticks(range(int(lata_historyczne.min()), 2041, 2))
    ax.grid(axis="y", linestyle=":", alpha=0.55)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(loc="upper left")
    fig.tight_layout()
    fig.savefig(PLIK_WYKRESU, dpi=220)
    plt.close(fig)

    print(f"Zakres historii: {int(lata_historyczne.min())}–{rok_bazowy}")
    print(f"PKB bazowe ({rok_bazowy}): {pkb_bazowe:.1f} PPS/osobę")
    print(f"Nachylenie trendu: {nachylenie:.1f} PPS/osobę rocznie")
    print(f"R² trendu historycznego: {r2:.4f}")
    print(f"Zapisano tabelę: {PLIK_WYNIKOWY}")
    print(f"Zapisano wykres: {PLIK_WYKRESU}")
    print(
        wynik[wynik["rok"].isin([2026, 2030, 2035, 2040])]
        .round(1)
        .to_string(index=False)
    )


if __name__ == "__main__":
    main()
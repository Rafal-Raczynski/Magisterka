"""Schemat obliczeń do rozdziału 4 (Rys. 4.1).

Uruchomienie:  .venv\\Scripts\\python.exe Rozdzial_4\\kod_rysunkow\\rys_4_1_schemat_obliczen.py
Wynik:         Rozdzial_4\\rysunki\\Rys_4_1_schemat_obliczen.png

Aby zmienić schemat, edytuj listę ETAPY poniżej: (tytuł, podtytuł, kolor).
Podtytuł może być pustym tekstem "".
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

WYJSCIE = Path(__file__).resolve().parents[1] / "rysunki" / "Rys_4_1_schemat_obliczen.png"

# Kolory: (tło, obramowanie)
NIEBIESKI = ("#dbeafe", "#1d4ed8")
ZIELONY = ("#dcfce7", "#15803d")
POMARANCZ = ("#fef3c7", "#b45309")

ETAPY = [
    ("Dane panelowe", "państwa europejskie", NIEBIESKI),
    ("Model udziału EV", "w nowych rejestracjach", NIEBIESKI),
    ("Scenariusze 2026–2040", "PKB i ładowarki", NIEBIESKI),
    ("Liczba EV we flocie", " ", ZIELONY),
    ("Zapotrzebowanie", "energia elektryczna", ZIELONY),
    ("Rozdział 5", "wpływ na KSE", POMARANCZ),
]

# Wymiary w jednostkach rysunku (oś X: 0–10, oś Y: 0–16)
WYSOKOSC_POLA = 1.55
SZEROKOSC_POLA = 7.0
ODSTEP = 1.0
ROZMIAR_TYTULU = 12
ROZMIAR_PODTYTULU = 10


def main() -> None:
    fig, ax = plt.subplots(figsize=(5, 8))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 16)
    ax.axis("off")

    y = 16 - 0.6 - WYSOKOSC_POLA / 2
    poprzedni_y = None
    for tytul, podtytul, (tlo, ramka) in ETAPY:
        ax.add_patch(
            FancyBboxPatch(
                (5 - SZEROKOSC_POLA / 2, y - WYSOKOSC_POLA / 2),
                SZEROKOSC_POLA,
                WYSOKOSC_POLA,
                boxstyle="round,pad=0.02,rounding_size=0.25",
                linewidth=1.8,
                facecolor=tlo,
                edgecolor=ramka,
            )
        )
        if podtytul:
            ax.text(5, y + 0.25, tytul, ha="center", va="center",
                    fontsize=ROZMIAR_TYTULU, fontweight="bold", color="#111827")
            ax.text(5, y - 0.35, podtytul, ha="center", va="center",
                    fontsize=ROZMIAR_PODTYTULU, color="#374151")
        else:
            ax.text(5, y, tytul, ha="center", va="center",
                    fontsize=ROZMIAR_TYTULU, fontweight="bold", color="#111827")
        if poprzedni_y is not None:
            ax.add_patch(
                FancyArrowPatch(
                    (5, poprzedni_y - WYSOKOSC_POLA / 2),
                    (5, y + WYSOKOSC_POLA / 2),
                    arrowstyle="-|>",
                    mutation_scale=18,
                    linewidth=1.8,
                    color="#374151",
                )
            )
        poprzedni_y = y
        y -= WYSOKOSC_POLA + ODSTEP

    fig.savefig(WYJSCIE, dpi=200, bbox_inches="tight", facecolor="white")
    print(f"Zapisano: {WYJSCIE}")


if __name__ == "__main__":
    main()

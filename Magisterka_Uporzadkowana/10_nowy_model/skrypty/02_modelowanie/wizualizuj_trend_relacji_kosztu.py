from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

KATALOG_PROJEKTU = Path(__file__).resolve().parents[2]
KATALOG_DANYCH = KATALOG_PROJEKTU / "dane_przetworzone"
PLIK_PANELU = KATALOG_DANYCH / "panele_analityczne" / "panel_analityczny_podstawowy.csv"
KATALOG_SCENARIUSZY = KATALOG_DANYCH / "scenariusze"
PLIK_RELACJI = KATALOG_SCENARIUSZY / "prognoza_relacji_kosztu_polska_2026_2040.csv"

# Wczytaj dane
panel = pd.read_csv(PLIK_PANELU)
polska_hist = panel[panel["panstwo"] == "Polska"].copy()
prognoza = pd.read_csv(PLIK_RELACJI)

# Przygotuj dane do wykresu
hist = polska_hist[["rok", "relacja_kosztu_ev_do_benzyny"]].dropna()
prog = prognoza[["rok", "relacja_kosztu_ev_do_benzyny"]]

# Oblicz linię trendu (2008-2025)
z = np.polyfit(hist["rok"], hist["relacja_kosztu_ev_do_benzyny"], 1)
p = np.poly1d(z)

# Lata dla linii trendu
lata_trend = np.arange(2008, 2041)
wartosci_trend = p(lata_trend)

# Wykres
plt.figure(figsize=(12, 7))
plt.plot(hist["rok"], hist["relacja_kosztu_ev_do_benzyny"], 
         'o-', linewidth=2, markersize=8, label="Dane historyczne (2008-2025)", color="navy")
plt.plot(prog["rok"], prog["relacja_kosztu_ev_do_benzyny"], 
         's--', linewidth=2, markersize=8, label="Prognoza (2026-2040)", color="red")
plt.plot(lata_trend, wartosci_trend, 
         ':', linewidth=2, alpha=0.7, label=f"Trend: y={z[0]:.5f}x + {z[1]:.2f}", color="green")

# Pionowa linia podziału
plt.axvline(x=2025.5, color="gray", linestyle="-", linewidth=1, alpha=0.5)
plt.text(2015, 0.55, "Historia", fontsize=10, alpha=0.7, ha="center")
plt.text(2032, 0.55, "Prognoza", fontsize=10, alpha=0.7, ha="center")

plt.xlabel("Rok", fontsize=12, fontweight="bold")
plt.ylabel("Relacja kosztu EV do benzyny", fontsize=12, fontweight="bold")
plt.title("Trend relacji kosztu energii elektrycznej do benzyny: Polska 2008-2040", 
          fontsize=13, fontweight="bold")
plt.legend(fontsize=11, loc="upper left")
plt.grid(True, alpha=0.3)
plt.ylim([0.25, 0.6])

plt.tight_layout()
katalog_wykresy = KATALOG_DANYCH / "wykresy"
katalog_wykresy.mkdir(parents=True, exist_ok=True)
ściezka_wykresu = katalog_wykresy / "trend_relacji_kosztu_2008_2040.png"
plt.savefig(ściezka_wykresu, dpi=300, bbox_inches="tight")
print(f"Wykres zapisany: {ściezka_wykresu}")
plt.show()

# Statystyki
print("\n=== Statystyki trendu ===")
print(f"Równanie trendu: y = {z[0]:.6f}*x + {z[1]:.2f}")
print(f"\nWartości w kluczowych latach:")
print(f"  2008 (początek panelu): {p(2008):.4f}")
print(f"  2015: {p(2015):.4f}")
print(f"  2020 (początek ery EV): {p(2020):.4f}")
print(f"  2025 (koniec treningu modelu): {p(2025):.4f}")
print(f"  2026 (początek prognozy): {p(2026):.4f}")
print(f"  2030: {p(2030):.4f}")
print(f"  2040 (koniec prognozy): {p(2040):.4f}")
print(f"\nGradient trendu: {z[0]:.6f} rocznie (zmiana relacji/rok)")
print(f"\nUwaga: Trend został dopasowany do danych od 2008 (pre-EV) do 2025 (era EV).")

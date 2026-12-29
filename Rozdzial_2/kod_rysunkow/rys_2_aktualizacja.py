"""Wykresy do rozdziału 2 (Rys. 2.2, 2.3, 2.5, 2.6) w wersji z aktualnymi danymi EAFO.

Uruchomienie:  .venv\\Scripts\\python.exe Rozdzial_2\\kod_rysunkow\\rys_2_aktualizacja.py
Wynik:         Rozdzial_2\\rysunki\\Rys_2_2_..._2025.png, Rys_2_3_..._2008_2025.png,
               Rys_2_5_..._2025Q4.png, Rys_2_6_..._2025Q4.png

Rys. 2.2 i 2.3 korzystają z panelu samochodów (dane EAFO; dla Polski eksport z 29.12.2026),
Rys. 2.5 i 2.6 z eksportów liczby punktów ładowania (stan na koniec 2025 r., IV kwartał).
"""
import glob
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

KATALOG = Path(__file__).resolve().parents[2]
MODEL = KATALOG / "Magisterka_Uporzadkowana" / "10_nowy_model"
PANEL = MODEL / "dane_przetworzone" / "tabele_panelowe" / "tabela_samochody_panel.csv"
LADOWARKI = MODEL / "dane_surowe" / "ladowarki"
WYJ = KATALOG / "Rozdzial_2" / "rysunki"
KWARTAL = "2025 Q4"


def nazwa(kraj: str) -> str:
    return kraj.replace("_", " ")


def punkty_kraju(kraj: str) -> pd.DataFrame:
    plik = glob.glob(str(LADOWARKI / kraj / "01_wszystkie_punkty" / "*.csv"))[0]
    df = pd.read_csv(plik).rename(columns={"Category": "kwartal"})
    return df.dropna(subset=["AC", "DC"], how="all")


def rys_2_2(panel: pd.DataFrame) -> None:
    t = panel[panel["rok"] == 2025].dropna(subset=["procent_ev_we_flocie"])
    t = t.sort_values("procent_ev_we_flocie", ascending=False)
    kolory = ["red" if k == "Polska" else "blue" for k in t["panstwo"]]
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.bar([nazwa(k) for k in t["panstwo"]], t["procent_ev_we_flocie"], color=kolory)
    ax.set_title("Procentowy udział floty samochodów elektrycznych według kraju w Europie (2025)")
    ax.set_xlabel("Kraj")
    ax.set_ylabel("Procentowy udział floty samochodów elektrycznych (BEV + PHEV)")
    plt.xticks(rotation=45, ha="right")
    fig.tight_layout()
    fig.savefig(WYJ / "Rys_2_2_udzial_floty_ev_europa_2025.png", dpi=150)
    plt.close(fig)


def rys_2_3(panel: pd.DataFrame) -> None:
    pl = panel[(panel["panstwo"] == "Polska") & panel["rok"].between(2008, 2025)]
    pl = pl.fillna({"liczba_ev_we_flocie": 0})
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.plot(pl["rok"], pl["liczba_ev_we_flocie"], marker="o")
    ax.set_title("Rozwój liczby samochodów elektrycznych (BEV + PHEV) w Polsce")
    ax.set_xlabel("Rok")
    ax.set_ylabel("Liczba samochodów elektrycznych (BEV + PHEV)")
    ax.set_xticks(list(pl["rok"]))
    ax.grid(True)
    fig.tight_layout()
    fig.savefig(WYJ / "Rys_2_3_flota_ev_polska_2008_2025.png", dpi=150)
    plt.close(fig)


def rys_2_5() -> None:
    wiersze = []
    for kat in sorted(p.name for p in LADOWARKI.iterdir() if p.is_dir()):
        df = punkty_kraju(kat)
        w = df[df["kwartal"] == KWARTAL]
        if not w.empty:
            wiersze.append((kat, float(w["AC"].iloc[0]), float(w["DC"].iloc[0])))
    d = pd.DataFrame(wiersze, columns=["kraj", "AC", "DC"])
    d["razem"] = d["AC"] + d["DC"]
    d = d.sort_values("razem", ascending=False)
    fig, ax = plt.subplots(figsize=(14, 8))
    etykiety = [nazwa(k) for k in d["kraj"]]
    ax.bar(etykiety, d["AC"], color=["red" if k == "Polska" else "skyblue" for k in d["kraj"]], label="Ładowarki AC")
    ax.bar(etykiety, d["DC"], bottom=d["AC"], color=["darkred" if k == "Polska" else "steelblue" for k in d["kraj"]], label="Ładowarki DC")
    ax.set_title("Liczba punktów ładowania AC i DC w krajach Europy (IV kwartał 2025)")
    ax.set_xlabel("Kraj")
    ax.set_ylabel("Liczba punktów ładowania")
    handles, labels = ax.get_legend_handles_labels()
    ax.legend(handles[:2], labels[:2])
    plt.xticks(rotation=45, ha="right")
    fig.tight_layout()
    fig.savefig(WYJ / "Rys_2_5_punkty_ladowania_europa_2025Q4.png", dpi=150)
    plt.close(fig)
    print(d.head(4).to_string(index=False))
    print(d[d["kraj"] == "Polska"].to_string(index=False), "pozycja:", list(d["kraj"]).index("Polska") + 1, "z", len(d))


def rys_2_6() -> None:
    df = punkty_kraju("Polska")
    df = df[df["kwartal"].between("2020 Q1", KWARTAL)]
    df = df.assign(razem=df["AC"] + df["DC"])
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.plot(df["kwartal"], df["razem"], marker="o", color="red", label="Suma punktów ładowania (AC + DC)")
    ax.set_title("Rozwój łącznej liczby punktów ładowania AC i DC w Polsce")
    ax.set_xlabel("Kwartał")
    ax.set_ylabel("Liczba punktów ładowania")
    ax.grid(True)
    ax.legend()
    plt.xticks(rotation=45, ha="right")
    fig.tight_layout()
    fig.savefig(WYJ / "Rys_2_6_punkty_ladowania_polska_2025Q4.png", dpi=150)
    plt.close(fig)
    print(df.tail(4)[["kwartal", "AC", "DC", "razem"]].to_string(index=False))


def main() -> None:
    panel = pd.read_csv(PANEL)
    rys_2_2(panel)
    rys_2_3(panel)
    rys_2_5()
    rys_2_6()


if __name__ == "__main__":
    main()

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy.optimize import curve_fit


KATALOG_PROJEKTU = Path(__file__).resolve().parents[2]
KATALOG_DANYCH = KATALOG_PROJEKTU / "dane_przetworzone"
KATALOG_WYNIKOW = KATALOG_PROJEKTU / "wyniki" / "wyniki_modelu"
KATALOG_WYKRESOW = KATALOG_PROJEKTU / "wyniki" / "wykresy"
PLIK_PANELU_PODSTAWOWEGO = (
    KATALOG_DANYCH / "panele_analityczne" / "panel_analityczny_podstawowy.csv"
)
PLIK_PANELU_ROZSZERZONEGO = (
    KATALOG_DANYCH / "panele_analityczne" / "panel_analityczny_rozszerzony.csv"
)
PLIK_LADOWAREK = KATALOG_DANYCH / "tabele_panelowe" / "tabela_ladowarki_panel.csv"
PLIK_WYNIKOWY = (
    KATALOG_WYNIKOW
    / "prognoza_scenariusze_wejsciowe_ev_2026_2040.csv"
)
PLIK_WYKRESU = (
    KATALOG_WYKRESOW / "scenariusze_wejsciowe_ev_2020_2040.png"
)
PLIK_WYKRESU_WEJSC = (
    KATALOG_WYKRESOW / "sciezki_wejsciowe_scenariuszy_ev_2020_2040.png"
)
LATA_PROGNOZY = np.arange(2026, 2041)
SCENARIUSZE = {
    "ostrozny": {"okno_pkb": (2008, 2025), "mnoznik_ladowarek": 0.75},
    "bazowy": {"okno_pkb": (2015, 2025), "mnoznik_ladowarek": 1.0},
    "przyspieszony": {"okno_pkb": (2020, 2025), "mnoznik_ladowarek": 1.25},
}


def logit(udzial: pd.Series) -> pd.Series:
    udzial = udzial.clip(1e-6, 1 - 1e-6)
    return np.log(udzial / (1 - udzial))


def sigmoid(wartosc: pd.Series) -> pd.Series:
    return 1 / (1 + np.exp(-wartosc))


def funkcja_logistyczna(
    rok: np.ndarray, maksimum: float, tempo: float, punkt_przegiecia: float
) -> np.ndarray:
    return maksimum / (1 + np.exp(-tempo * (rok - punkt_przegiecia)))


def macierz_modelu(dane: pd.DataFrame, panstwa: list[str]) -> pd.DataFrame:
    cechy = dane[
        ["pkb_per_capita_pps", "log_punkty_ladowania_na_100_tys_mieszkancow"]
    ].rename(
        columns={
            "pkb_per_capita_pps": "pkb",
            "log_punkty_ladowania_na_100_tys_mieszkancow": "log_ladowarki",
        }
    )
    efekty = pd.get_dummies(dane["panstwo"], prefix="panstwo", dtype=float)
    efekty = efekty.reindex(
        columns=[f"panstwo_{panstwo}" for panstwo in panstwa[1:]],
        fill_value=0,
    )
    return sm.add_constant(pd.concat([cechy, efekty], axis=1), has_constant="add")


def nachylenie_pkb(panel: pd.DataFrame, zakres: tuple[int, int]) -> float:
    poczatek, koniec = zakres
    dane = panel.loc[
        panel["rok"].between(poczatek, koniec), ["rok", "pkb_per_capita_pps"]
    ].dropna()
    return float(np.polyfit(dane["rok"], dane["pkb_per_capita_pps"], 1)[0])


def main() -> None:
    panel_podstawowy = pd.read_csv(PLIK_PANELU_PODSTAWOWEGO)
    polska_pkb = panel_podstawowy.loc[
        panel_podstawowy["panstwo"] == "Polska"
    ].dropna(subset=["rok", "pkb_per_capita_pps"])
    pkb_2025 = float(
        polska_pkb.loc[polska_pkb["rok"] == 2025, "pkb_per_capita_pps"].iloc[0]
    )
    nachylenia = {
        nazwa: nachylenie_pkb(polska_pkb, zalozenia["okno_pkb"])
        for nazwa, zalozenia in SCENARIUSZE.items()
    }

    panel_ladowarek = pd.read_csv(PLIK_LADOWAREK)
    historia_ladowarek = panel_ladowarek.loc[
        panel_ladowarek["panstwo"] == "Polska"
    ].dropna(subset=["rok", "punkty_ladowania_na_100_tys_mieszkancow"])
    parametry_ladowarek, _ = curve_fit(
        funkcja_logistyczna,
        historia_ladowarek["rok"],
        historia_ladowarek["punkty_ladowania_na_100_tys_mieszkancow"],
        p0=[300, 0.5, 2028],
        bounds=([50, 0.01, 2010], [10_000, 3, 2050]),
        maxfev=100_000,
    )
    ladowarki_2025 = float(
        historia_ladowarek.loc[
            historia_ladowarek["rok"] == 2025,
            "punkty_ladowania_na_100_tys_mieszkancow",
        ].iloc[0]
    )
    dopasowanie_logistyczne = funkcja_logistyczna(
        LATA_PROGNOZY, *parametry_ladowarek
    )
    poziom_logistyczny_2025 = float(
        funkcja_logistyczna(np.array([2025]), *parametry_ladowarek)[0]
    )
    przyrost_logistyczny = np.maximum(
        dopasowanie_logistyczne - poziom_logistyczny_2025, 0
    )

    dane = pd.read_csv(PLIK_PANELU_ROZSZERZONEGO)
    wymagane = [
        "panstwo",
        "rok",
        "procent_ev_w_nowych_rejestracjach",
        "pkb_per_capita_pps",
        "relacja_kosztu_ev_do_benzyny",
        "punkty_ladowania_na_100_tys_mieszkancow",
    ]
    dane = dane.dropna(subset=wymagane).copy()
    dane["logit_ev"] = logit(
        dane["procent_ev_w_nowych_rejestracjach"] / 100
    )
    dane["log_punkty_ladowania_na_100_tys_mieszkancow"] = np.log1p(
        dane["punkty_ladowania_na_100_tys_mieszkancow"].clip(lower=0)
    )
    panstwa = sorted(dane["panstwo"].unique())
    x = macierz_modelu(dane, panstwa)
    model = sm.OLS(dane["logit_ev"], x).fit(
        cov_type="cluster", cov_kwds={"groups": dane["panstwo"]}
    )
    wiersz_2025 = dane.loc[
        (dane["panstwo"] == "Polska") & (dane["rok"] == 2025)
    ]
    if wiersz_2025.empty:
        raise ValueError("Brak obserwacji Polski z 2025 r. do zakotwiczenia prognozy.")
    dopasowanie_2025_logit = float(
        model.predict(x.loc[wiersz_2025.index]).iloc[0]
    )
    udzial_2025 = float(
        wiersz_2025["procent_ev_w_nowych_rejestracjach"].iloc[0]
    ) / 100
    korekta_zakotwiczenia = logit(pd.Series([udzial_2025])).iloc[0] - dopasowanie_2025_logit

    scenariusze = []
    for nazwa, zalozenia in SCENARIUSZE.items():
        pkb_slope = nachylenia[nazwa]
        pkb = pkb_2025 + pkb_slope * (LATA_PROGNOZY - 2025)
        mnoznik_ladowarek = zalozenia["mnoznik_ladowarek"]
        ladowarki = ladowarki_2025 + mnoznik_ladowarek * przyrost_logistyczny
        przyszlosc = pd.DataFrame(
            {
                "panstwo": "Polska",
                "rok": LATA_PROGNOZY,
                "pkb_per_capita_pps": pkb,
                "punkty_ladowania_na_100_tys_mieszkancow": ladowarki,
                "okno_trendu_pkb": (
                    f"{zalozenia['okno_pkb'][0]}-{zalozenia['okno_pkb'][1]}"
                ),
                "tempo_pkb_pps_na_rok": pkb_slope,
                "mnoznik_przyrostu_ladowarek": mnoznik_ladowarek,
            }
        )
        przyszlosc["log_punkty_ladowania_na_100_tys_mieszkancow"] = np.log1p(
            przyszlosc["punkty_ladowania_na_100_tys_mieszkancow"].clip(lower=0)
        )
        x_przyszlosc = macierz_modelu(przyszlosc, panstwa).reindex(
            columns=x.columns, fill_value=0
        )
        przyszlosc["scenariusz"] = nazwa
        przyszlosc["prognozowany_udzial_ev_procent"] = (
            sigmoid(model.predict(x_przyszlosc) + korekta_zakotwiczenia) * 100
        )
        scenariusze.append(przyszlosc)

    wynik = pd.concat(scenariusze, ignore_index=True)
    KATALOG_WYNIKOW.mkdir(parents=True, exist_ok=True)
    KATALOG_WYKRESOW.mkdir(parents=True, exist_ok=True)
    wynik.to_csv(PLIK_WYNIKOWY, index=False, encoding="utf-8-sig")

    historia_ev = panel_podstawowy.loc[
        (panel_podstawowy["panstwo"] == "Polska")
        & panel_podstawowy["rok"].between(2020, 2025)
    ].dropna(subset=["procent_ev_w_nowych_rejestracjach"])
    kolory = {
        "ostrozny": "#d97706",
        "bazowy": "#176b87",
        "przyspieszony": "#15803d",
    }
    etykiety = {
        "ostrozny": "Ostrożny",
        "bazowy": "Bazowy",
        "przyspieszony": "Przyspieszone wejścia",
    }
    fig, ax = plt.subplots(figsize=(12, 7))
    ax.plot(
        historia_ev["rok"],
        historia_ev["procent_ev_w_nowych_rejestracjach"],
        "o-",
        color="#374151",
        linewidth=2.2,
        label="Dane historyczne",
    )
    for nazwa, grupa in wynik.groupby("scenariusz"):
        ax.plot(
            np.r_[2025, grupa["rok"]],
            np.r_[
                float(
                    historia_ev.loc[
                        historia_ev["rok"] == 2025,
                        "procent_ev_w_nowych_rejestracjach",
                    ].iloc[0]
                ),
                grupa["prognozowany_udzial_ev_procent"],
            ],
            "o-",
            linewidth=2.4,
            color=kolory[nazwa],
            label=etykiety[nazwa],
        )
    ax.set_title("Scenariusze udziału EV przy różnych ścieżkach PKB i ładowarek")
    ax.set_xlabel("Rok")
    ax.set_ylabel("Udział EV w nowych rejestracjach (%)")
    ax.set_xlim(2020, 2040.5)
    ax.set_ylim(0, 100)
    ax.set_xticks(range(2020, 2041, 2))
    ax.grid(axis="y", linestyle=":", alpha=0.55)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(loc="upper left")
    fig.tight_layout()
    fig.savefig(PLIK_WYKRESU, dpi=220)
    plt.close(fig)

    historia_pkb = polska_pkb.loc[polska_pkb["rok"].between(2020, 2025)]
    historia_ladowarek_wykres = historia_ladowarek.loc[
        historia_ladowarek["rok"].between(2020, 2025)
    ]
    fig, axes = plt.subplots(2, 1, figsize=(12, 9), sharex=True)
    axes[0].plot(
        historia_pkb["rok"],
        historia_pkb["pkb_per_capita_pps"],
        "o-",
        color="#374151",
        linewidth=2.2,
        label="Dane historyczne",
    )
    axes[1].plot(
        historia_ladowarek_wykres["rok"],
        historia_ladowarek_wykres["punkty_ladowania_na_100_tys_mieszkancow"],
        "o-",
        color="#374151",
        linewidth=2.2,
        label="Dane historyczne",
    )
    for nazwa, grupa in wynik.groupby("scenariusz"):
        axes[0].plot(
            np.r_[2025, grupa["rok"]],
            np.r_[pkb_2025, grupa["pkb_per_capita_pps"]],
            "o-",
            linewidth=2.4,
            color=kolory[nazwa],
            label=etykiety[nazwa],
        )
        axes[1].plot(
            np.r_[2025, grupa["rok"]],
            np.r_[ladowarki_2025, grupa["punkty_ladowania_na_100_tys_mieszkancow"]],
            "o-",
            linewidth=2.4,
            color=kolory[nazwa],
            label=etykiety[nazwa],
        )
    axes[0].set_title("PKB per capita (PPS)")
    axes[0].set_ylabel("PPS na mieszkańca")
    axes[1].set_title("Publiczne punkty ładowania")
    axes[1].set_ylabel("Punkty na 100 tys. mieszkańców")
    axes[1].set_xlabel("Rok")
    for ax in axes:
        ax.set_xlim(2020, 2040.5)
        ax.set_xticks(range(2020, 2041, 2))
        ax.grid(axis="y", linestyle=":", alpha=0.55)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.legend(loc="upper left", ncol=2)
    fig.suptitle("Wejściowe ścieżki scenariuszy dla Polski")
    fig.tight_layout()
    fig.savefig(PLIK_WYKRESU_WEJSC, dpi=220)
    plt.close(fig)

    print(f"R2 modelu PKB + ładowarki: {model.rsquared:.4f}")
    print(f"Obserwacje estymacyjne: {len(dane)}; państwa: {len(panstwa)}")
    print(f"Udział rzeczywisty EV w Polsce w 2025 r.: {udzial_2025 * 100:.2f}%")
    print(f"Korekta zakotwiczenia prognozy (logit): {korekta_zakotwiczenia:.4f}")
    print("Relacja kosztu nie jest regresorem w tym wariancie.")
    print(f"Zapisano scenariusze: {PLIK_WYNIKOWY}")
    print(f"Zapisano wykres: {PLIK_WYKRESU}")
    print(f"Zapisano wykres wejść: {PLIK_WYKRESU_WEJSC}")
    print(
        wynik[wynik["rok"].isin([2026, 2030, 2035, 2040])]
        .groupby("scenariusz")
        .tail(1)[
            [
                "scenariusz",
                "rok",
                "pkb_per_capita_pps",
                "punkty_ladowania_na_100_tys_mieszkancow",
                "prognozowany_udzial_ev_procent",
            ]
        ]
        .to_string(index=False)
    )


if __name__ == "__main__":
    main()
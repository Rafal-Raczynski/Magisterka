from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
from sklearn.metrics import mean_absolute_error, mean_squared_error


KATALOG_PROJEKTU = Path(__file__).resolve().parents[2]
KATALOG_DANYCH = KATALOG_PROJEKTU / "dane_przetworzone"
KATALOG_WYNIKOW = KATALOG_PROJEKTU / "wyniki" / "wyniki_modelu"
PLIK_PANELU = (
    KATALOG_DANYCH
    / "panele_analityczne"
    / "panel_analityczny_rozszerzony.csv"
)
PLIK_SCENARIUSZA = (
    KATALOG_DANYCH / "scenariusze" / "scenariusz_ev_2026_2040.csv"
)
PLIK_HISTORII = (
    KATALOG_WYNIKOW
    / "wyniki_modelu_ev_z_ladowarkami_bez_relacji_historyczne.csv"
)
PLIK_PARAMETROW = (
    KATALOG_WYNIKOW / "parametry_modelu_ev_z_ladowarkami_bez_relacji.csv"
)
PLIK_STATYSTYK = (
    KATALOG_WYNIKOW / "statystyki_modelu_ev_z_ladowarkami_bez_relacji.csv"
)
PLIK_DOPASOWANIA = (
    KATALOG_WYNIKOW / "miary_dopasowania_modelu_ev_z_ladowarkami_bez_relacji.csv"
)
PLIK_PROGNOZY = (
    KATALOG_WYNIKOW
    / "prognoza_udzialu_ev_z_ladowarkami_bez_relacji_2026_2040.csv"
)
ZMIENNE_MODELU = ["pkb_per_capita_pps", "log_punkty_ladowania_na_100_tys_mieszkancow"]


def logit(udzial: pd.Series) -> pd.Series:
    udzial = udzial.clip(1e-6, 1 - 1e-6)
    return np.log(udzial / (1 - udzial))


def sigmoid(wartosc: pd.Series) -> pd.Series:
    return 1 / (1 + np.exp(-wartosc))


def macierz_modelu(dane: pd.DataFrame, panstwa: list[str]) -> pd.DataFrame:
    cechy = dane[ZMIENNE_MODELU].copy().rename(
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


def main() -> None:
    dane = pd.read_csv(PLIK_PANELU)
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
    dopasowanie = sigmoid(model.predict(x)) * 100
    historia = dane[
        ["panstwo", "rok", "procent_ev_w_nowych_rejestracjach"]
    ].rename(columns={"procent_ev_w_nowych_rejestracjach": "udzial_ev_procent"})
    historia["udzial_ev_dopasowany_procent"] = dopasowanie

    KATALOG_WYNIKOW.mkdir(parents=True, exist_ok=True)
    historia.to_csv(PLIK_HISTORII, index=False, encoding="utf-8-sig")
    pd.DataFrame(
        {"parametr": model.params.index, "wartosc": model.params.values}
    ).to_csv(PLIK_PARAMETROW, index=False, encoding="utf-8-sig")
    przedzialy = model.conf_int()
    statystyki = pd.DataFrame(
        {
            "parametr": model.params.index,
            "wspolczynnik": model.params.values,
            "blad_standardowy": model.bse.values,
            "statystyka_z": model.tvalues.values,
            "p_value": model.pvalues.values,
            "przedzial_ufnosci_95_lewy": przedzialy[0].values,
            "przedzial_ufnosci_95_prawy": przedzialy[1].values,
        }
    )
    statystyki.to_csv(PLIK_STATYSTYK, index=False, encoding="utf-8-sig")

    y = historia["udzial_ev_procent"]
    y_hat = historia["udzial_ev_dopasowany_procent"]
    miary = pd.DataFrame(
        {
            "miara": ["r2", "mae", "rmse", "liczba_obserwacji", "liczba_panstw"],
            "wartosc": [
                model.rsquared,
                mean_absolute_error(y, y_hat),
                mean_squared_error(y, y_hat) ** 0.5,
                len(dane),
                len(panstwa),
            ],
        }
    )
    miary.to_csv(PLIK_DOPASOWANIA, index=False, encoding="utf-8-sig")

    scenariusz = pd.read_csv(PLIK_SCENARIUSZA)
    wymagane_przyszle = [
        "panstwo",
        "rok",
        "pkb_per_capita_pps",
        "punkty_ladowania_na_100_tys_mieszkancow",
    ]
    scenariusz = scenariusz.dropna(subset=wymagane_przyszle).copy()
    scenariusz["log_punkty_ladowania_na_100_tys_mieszkancow"] = np.log1p(
        scenariusz["punkty_ladowania_na_100_tys_mieszkancow"].clip(lower=0)
    )
    x_przyszlosc = macierz_modelu(scenariusz, panstwa).reindex(
        columns=x.columns, fill_value=0
    )
    scenariusz["prognozowany_udzial_ev_procent"] = (
        sigmoid(model.predict(x_przyszlosc)) * 100
    )
    scenariusz.to_csv(PLIK_PROGNOZY, index=False, encoding="utf-8-sig")

    print(f"R2: {model.rsquared:.4f}")
    print(f"Obserwacje estymacyjne: {len(dane)}")
    print(f"Państwa estymacyjne: {len(panstwa)}")
    print(f"Zapisano statystyki: {PLIK_STATYSTYK}")
    print(f"Zapisano prognozę: {PLIK_PROGNOZY}")
    print(
        scenariusz.loc[
            (scenariusz["panstwo"] == "Polska")
            & scenariusz["rok"].isin([2026, 2030, 2035, 2040]),
            ["rok", "prognozowany_udzial_ev_procent"],
        ].to_string(index=False)
    )


if __name__ == "__main__":
    main()
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


KATALOG_PROJEKTU = Path(__file__).resolve().parents[2]
PLIK_PANELU = (
    KATALOG_PROJEKTU
    / "dane_przetworzone"
    / "panele_analityczne"
    / "panel_analityczny_podstawowy.csv"
)
PLIK_PANELU_ROZSZERZONY = (
    KATALOG_PROJEKTU
    / "dane_przetworzone"
    / "panele_analityczne"
    / "panel_analityczny_rozszerzony.csv"
)
PLIK_WYNIKOWY = (
    KATALOG_PROJEKTU
    / "wyniki"
    / "wyniki_modelu"
    / "walidacja_historyczna_modeli_ev.csv"
)


def logit(udzial: pd.Series) -> pd.Series:
    udzial = udzial.clip(1e-6, 1 - 1e-6)
    return np.log(udzial / (1 - udzial))


def przygotuj(dane: pd.DataFrame, kolumny: list[str]) -> pd.DataFrame:
    dane = dane.dropna(subset=kolumny).copy()
    dane["logit_ev"] = logit(dane["procent_ev_w_nowych_rejestracjach"] / 100)
    # Dodaj log_ladowarki tylko jeśli kolumna istnieje
    if "punkty_ladowania_na_100_tys_mieszkancow" in dane.columns:
        dane["log_ladowarki"] = np.log1p(
            dane["punkty_ladowania_na_100_tys_mieszkancow"].clip(lower=0)
        )
    return dane


def macierz(dane: pd.DataFrame, panstwa: list[str], cechy: list[str]) -> pd.DataFrame:
    wynik = dane[cechy].copy()
    efekty = pd.get_dummies(dane["panstwo"], prefix="panstwo", dtype=float)
    efekty = efekty.reindex(
        columns=[f"panstwo_{panstwo}" for panstwo in panstwa[1:]],
        fill_value=0,
    )
    return sm.add_constant(pd.concat([wynik, efekty], axis=1), has_constant="add")


def ocen(model, x_test: pd.DataFrame, test: pd.DataFrame, nazwa: str) -> dict:
    przewidywany_logit = model.predict(x_test)
    przewidywany = 1 / (1 + np.exp(-przewidywany_logit)) * 100
    rzeczywisty = test["procent_ev_w_nowych_rejestracjach"]
    return {
        "model": nazwa,
        "r2_test": r2_score(rzeczywisty, przewidywany),
        "mae_test": mean_absolute_error(rzeczywisty, przewidywany),
        "rmse_test": mean_squared_error(rzeczywisty, przewidywany) ** 0.5,
        "obserwacje_test": len(test),
        "panstwa_test": test["panstwo"].nunique(),
    }


def main() -> None:
    panel_podstawowy = pd.read_csv(PLIK_PANELU)
    panel_rozszerzony = pd.read_csv(PLIK_PANELU_ROZSZERZONY)
    
    wyniki_metryki = []
    
    # Model bazowy: 2020-2025 (trening 2020-2023)
    panel_bazowy = panel_podstawowy[panel_podstawowy["rok"].between(2020, 2025)].copy()
    dane = panel_bazowy.rename(
        columns={
            "pkb_per_capita_pps": "pkb",
            "relacja_kosztu_ev_do_benzyny": "relacja",
        }
    )
    kolumny = ["panstwo", "rok", "procent_ev_w_nowych_rejestracjach", "pkb", "relacja"]
    dane = przygotuj(dane, kolumny)
    train_bazowy = dane[dane["rok"] <= 2023].copy()
    test_bazowy = dane[dane["rok"] >= 2024].copy()
    panstwa = sorted(train_bazowy["panstwo"].unique())
    cechy = ["pkb", "relacja"]
    x_train_bazowy = macierz(train_bazowy, panstwa, cechy)
    x_test_bazowy = macierz(test_bazowy, panstwa, cechy).reindex(columns=x_train_bazowy.columns, fill_value=0)
    model_bazowy = sm.OLS(train_bazowy["logit_ev"], x_train_bazowy).fit()
    wyniki_metryki.append(ocen(model_bazowy, x_test_bazowy, test_bazowy, "bazowy"))
    
    # Model z ładowarkami: 2020-2025 (trening 2020-2023)
    panel_rozszerzony_filtered = panel_rozszerzony[panel_rozszerzony["rok"].between(2020, 2025)].copy()
    dane = panel_rozszerzony_filtered.rename(
        columns={
            "pkb_per_capita_pps": "pkb",
            "relacja_kosztu_ev_do_benzyny": "relacja",
        }
    )
    kolumny = [
        "panstwo",
        "rok",
        "procent_ev_w_nowych_rejestracjach",
        "pkb",
        "relacja",
        "punkty_ladowania_na_100_tys_mieszkancow",
    ]
    dane = przygotuj(dane, kolumny)
    train_rozszerzony = dane[dane["rok"] <= 2023].copy()
    test_rozszerzony = dane[dane["rok"] >= 2024].copy()
    panstwa = sorted(train_rozszerzony["panstwo"].unique())
    cechy = ["pkb", "relacja", "log_ladowarki"]
    x_train_rozszerzony = macierz(train_rozszerzony, panstwa, cechy)
    x_test_rozszerzony = macierz(test_rozszerzony, panstwa, cechy).reindex(columns=x_train_rozszerzony.columns, fill_value=0)
    model_rozszerzony = sm.OLS(train_rozszerzony["logit_ev"], x_train_rozszerzony).fit()
    wyniki_metryki.append(ocen(model_rozszerzony, x_test_rozszerzony, test_rozszerzony, "z_ladowarkami"))
    
    # F-test dla log_ladowarki (tylko na wspólnych obserwacjach)
    # Użyj podzbioru bazowego który ma dane o ładowarkach
    train_wspolny = train_rozszerzony.copy()
    panstwa_wspolne = sorted(train_wspolny["panstwo"].unique())
    
    x_train_bazowy_wspolny = macierz(train_wspolny, panstwa_wspolne, ["pkb", "relacja"])
    x_train_rozszerzony_wspolny = macierz(train_wspolny, panstwa_wspolne, ["pkb", "relacja", "log_ladowarki"])
    
    model_bazowy_wspolny = sm.OLS(train_wspolny["logit_ev"], x_train_bazowy_wspolny).fit()
    model_rozszerzony_wspolny = sm.OLS(train_wspolny["logit_ev"], x_train_rozszerzony_wspolny).fit()
    
    # F-test Wald'a dla log_ladowarki
    f_test_result = model_rozszerzony_wspolny.f_test("log_ladowarki = 0")
    f_stat = f_test_result.statistic
    f_pvalue = f_test_result.pvalue
    
    # Wyniki główne
    wynik = pd.DataFrame(wyniki_metryki)
    PLIK_WYNIKOWY.parent.mkdir(parents=True, exist_ok=True)
    wynik.to_csv(PLIK_WYNIKOWY, index=False, encoding="utf-8-sig")
    print(wynik.to_string(index=False))
    print(f"\n{'='*60}")
    print(f"F-test dla log(Ładowarki):")
    print(f"F-statistic: {f_stat:.4f}")
    print(f"p-value: {f_pvalue:.6f}")
    print(f"{'='*60}")
    print(f"\nAIC / BIC porównanie (na wspólnych danych treningowych):")
    print(f"Model bazowy:      AIC = {model_bazowy_wspolny.aic:.2f}, BIC = {model_bazowy_wspolny.bic:.2f}")
    print(f"Model rozszerzony: AIC = {model_rozszerzony_wspolny.aic:.2f}, BIC = {model_rozszerzony_wspolny.bic:.2f}")
    print(f"Różnica AIC: {model_bazowy_wspolny.aic - model_rozszerzony_wspolny.aic:.2f} (niższe = lepsze)")
    print(f"\nZapisano: {PLIK_WYNIKOWY}")


if __name__ == "__main__":
    main()

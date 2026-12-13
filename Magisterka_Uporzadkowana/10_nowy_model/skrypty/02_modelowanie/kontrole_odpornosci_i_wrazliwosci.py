from pathlib import Path
import importlib.util

import numpy as np
import pandas as pd
import statsmodels.api as sm


KATALOG_PROJEKTU = Path(__file__).resolve().parents[2]
KATALOG_DANYCH = KATALOG_PROJEKTU / "dane_przetworzone"
KATALOG_WYNIKOW = KATALOG_PROJEKTU / "wyniki" / "wyniki_modelu"
PLIK_PANELU = KATALOG_DANYCH / "panele_analityczne" / "panel_analityczny_rozszerzony.csv"
PLIK_SAMOCHODY = KATALOG_DANYCH / "tabele_panelowe" / "tabela_samochody_panel.csv"
PLIK_SCENARIUSZY = KATALOG_WYNIKOW / "prognoza_scenariusze_wejsciowe_ev_2026_2040.csv"
PLIK_FLOTY_EV = KATALOG_WYNIKOW / "prognoza_scenariusze_wejsciowe_flota_energia_ev_2025_2040.csv"
PLIK_ODPORNOSCI = KATALOG_WYNIKOW / "test_odpornosc_modelu_scenariuszowego.csv"
PLIK_WRAZLIWOSCI = KATALOG_WYNIKOW / "wrazliwosc_floty_ev_na_rejestracje.csv"
PLIK_KROCZACEGO = KATALOG_WYNIKOW / "test_kroczacy_polska.csv"
PLIK_R2 = KATALOG_WYNIKOW / "rozklad_r2_modelu_scenariuszowego.csv"
SKRYPT_SCENARIUSZY = Path(__file__).resolve().parent / "prognozuj_scenariusze_wejsciowe_ev.py"
LIDERZY = ["Norwegia", "Holandia", "Dania", "Szwecja", "Finlandia", "Luksemburg"]

spec = importlib.util.spec_from_file_location("scenariusze", SKRYPT_SCENARIUSZY)
scenariusze = importlib.util.module_from_spec(spec)
spec.loader.exec_module(scenariusze)


def prognoza_2040(model, panstwa, wejscia: pd.DataFrame) -> dict:
    wynik = {}
    for nazwa, grupa in wejscia[wejscia["rok"] == 2040].groupby("scenariusz"):
        dane = grupa[
            ["panstwo", "pkb_per_capita_pps", "log_punkty_ladowania_na_100_tys_mieszkancow"]
        ]
        x = scenariusze.macierz_modelu(dane, panstwa).reindex(
            columns=model.params.index, fill_value=0
        )
        wynik[nazwa] = float(scenariusze.sigmoid(model.predict(x)).iloc[0] * 100)
    return wynik


def test_kroczacy_polska(panel: pd.DataFrame) -> pd.DataFrame:
    wspolna = panel.dropna(subset=["relacja_kosztu_ev_do_benzyny"])
    polska = wspolna[wspolna["panstwo"] == "Polska"]
    rekordy = []
    for rok_bazowy in (2022, 2023, 2024):
        uczace = wspolna[wspolna["rok"] <= rok_bazowy]
        panstwa = sorted(uczace["panstwo"].unique())
        model = sm.OLS(
            uczace["logit_ev"], scenariusze.macierz_modelu(uczace, panstwa)
        ).fit()

        def przewidywany_logit(dane: pd.DataFrame) -> float:
            x = scenariusze.macierz_modelu(dane, panstwa).reindex(
                columns=model.params.index, fill_value=0
            )
            return float(model.predict(x).iloc[0])

        bazowy = polska[polska["rok"] == rok_bazowy]
        testowy = polska[polska["rok"] == rok_bazowy + 1]
        reszta = float(bazowy["logit_ev"].iloc[0]) - przewidywany_logit(bazowy)
        logit_prognozy = przewidywany_logit(testowy)
        rekordy.append(
            {
                "rok_bazowy": rok_bazowy,
                "rok_testowy": rok_bazowy + 1,
                "rzeczywisty_udzial_procent": float(
                    testowy["procent_ev_w_nowych_rejestracjach"].iloc[0]
                ),
                "bez_korekty_procent": float(scenariusze.sigmoid(logit_prognozy)) * 100,
                "z_korekta_reszty_procent": float(
                    scenariusze.sigmoid(logit_prognozy + reszta)
                )
                * 100,
            }
        )
    return pd.DataFrame(rekordy)


def rozklad_r2(panel: pd.DataFrame) -> pd.DataFrame:
    def r2(y: np.ndarray, x: np.ndarray) -> float:
        reszty = y - x @ np.linalg.lstsq(x, y, rcond=None)[0]
        return 1 - float(reszty @ reszty) / float(((y - y.mean()) ** 2).sum())

    panstwa = sorted(panel["panstwo"].unique())
    x = scenariusze.macierz_modelu(panel, panstwa).to_numpy()
    y = panel["logit_ev"].to_numpy()
    kolumny_efektow = [0, *range(3, x.shape[1])]
    zmienne = ["pkb_per_capita_pps", "log_punkty_ladowania_na_100_tys_mieszkancow"]
    grupy = panel.groupby("panstwo")
    y_within = (panel["logit_ev"] - grupy["logit_ev"].transform("mean")).to_numpy()
    x_within = np.column_stack(
        [(panel[z] - grupy[z].transform("mean")).to_numpy() for z in zmienne]
    )
    wartosci = {
        "obserwacje": len(panel),
        "panstwa": len(panstwa),
        "r2_pelny_model": r2(y, x),
        "r2_tylko_efekty_panstw": r2(y, x[:, kolumny_efektow]),
        "r2_tylko_pkb_i_ladowarki": r2(y, x[:, :3]),
        "r2_within": r2(y_within, x_within),
        "korelacja_pkb_ln_ladowarki": float(panel[zmienne[0]].corr(panel[zmienne[1]])),
    }
    return pd.DataFrame({"miara": list(wartosci), "wartosc": list(wartosci.values())})


def main() -> None:
    panel = pd.read_csv(PLIK_PANELU).dropna(
        subset=[
            "panstwo",
            "rok",
            "procent_ev_w_nowych_rejestracjach",
            "pkb_per_capita_pps",
            "punkty_ladowania_na_100_tys_mieszkancow",
        ]
    )
    panel["logit_ev"] = scenariusze.logit(panel["procent_ev_w_nowych_rejestracjach"] / 100)
    panel["log_punkty_ladowania_na_100_tys_mieszkancow"] = np.log1p(
        panel["punkty_ladowania_na_100_tys_mieszkancow"].clip(lower=0)
    )
    wejscia = pd.read_csv(PLIK_SCENARIUSZY)
    wejscia = wejscia[wejscia["panstwo"] == "Polska"]

    wiersze = []
    for wylaczony in [None, *LIDERZY]:
        dane = panel if wylaczony is None else panel[panel["panstwo"] != wylaczony]
        panstwa = sorted(dane["panstwo"].unique())
        x = scenariusze.macierz_modelu(dane, panstwa)
        model = sm.OLS(dane["logit_ev"], x).fit()
        wiersze.append(
            {
                "wylaczone_panstwo": wylaczony or "brak",
                "obserwacje": len(dane),
                "panstwa": len(panstwa),
                "wspolczynnik_pkb": model.params["pkb"],
                "wspolczynnik_log_ladowarek": model.params["log_ladowarki"],
                **{
                    f"udzial_ev_2040_{nazwa}_procent": wartosc
                    for nazwa, wartosc in prognoza_2040(model, panstwa, wejscia).items()
                },
            }
        )
    pd.DataFrame(wiersze).to_csv(PLIK_ODPORNOSCI, index=False, encoding="utf-8-sig")

    samochody = pd.read_csv(PLIK_SAMOCHODY)
    polska_2025 = samochody[
        (samochody["panstwo"] == "Polska") & (samochody["rok"] == 2025)
    ].iloc[0]
    flota_ev = pd.read_csv(PLIK_FLOTY_EV, encoding="utf-8-sig")
    energia_na_ev = float(flota_ev["energia_na_ev_kwh_rocznie"].iloc[0])
    rejestracje_2025_trend = float(
        flota_ev.loc[flota_ev["rok"] == 2025, "szacowane_wszystkie_nowe_rejestracje"].iloc[0]
    )
    rejestracje_2025_eafo = float(
        polska_2025["liczba_ev_w_nowych_rejestracjach"]
        / (polska_2025["procent_ev_w_nowych_rejestracjach"] / 100)
    )
    warianty = {
        "trend_liniowy_2020_2024 (model)": None,
        "stale_na_poziomie_trendu_2025": rejestracje_2025_trend,
        "stale_na_poziomie_EAFO_2025": rejestracje_2025_eafo,
    }
    stan_2025 = float(polska_2025["liczba_ev_we_flocie"])
    rekordy = []
    for nazwa, grupa in flota_ev[flota_ev["rok"] >= 2026].groupby("scenariusz"):
        grupa = grupa.sort_values("rok")
        udzialy = grupa["prognozowany_udzial_ev_w_nowych_rejestracjach_procent"].to_numpy() / 100
        for wariant, stale in warianty.items():
            rejestracje = (
                grupa["szacowane_wszystkie_nowe_rejestracje"].to_numpy()
                if stale is None
                else np.full(len(grupa), stale)
            )
            stan = stan_2025 + np.cumsum(rejestracje * udzialy)
            rekordy.append(
                {
                    "scenariusz": nazwa,
                    "zalozenie_rejestracji": wariant,
                    "rejestracje_2040": rejestracje[-1],
                    "flota_ev_2040": stan[-1],
                    "energia_2040_twh": stan[-1] * energia_na_ev / 1e9,
                }
            )
    pd.DataFrame(rekordy).to_csv(PLIK_WRAZLIWOSCI, index=False, encoding="utf-8-sig")

    kroczacy = test_kroczacy_polska(panel)
    kroczacy.to_csv(PLIK_KROCZACEGO, index=False, encoding="utf-8-sig")
    for kolumna in ("bez_korekty_procent", "z_korekta_reszty_procent"):
        blad = kroczacy[kolumna] - kroczacy["rzeczywisty_udzial_procent"]
        print(
            f"Test kroczący, {kolumna}: MAE = {blad.abs().mean():.2f} p.p., "
            f"RMSE = {np.sqrt((blad ** 2).mean()):.2f} p.p."
        )
    print(kroczacy.round(2).to_string(index=False))

    r2_rozklad = rozklad_r2(panel)
    r2_rozklad.to_csv(PLIK_R2, index=False, encoding="utf-8-sig")
    print(r2_rozklad.round(4).to_string(index=False))

    print(pd.DataFrame(wiersze).round(4).to_string(index=False))
    print(pd.DataFrame(rekordy).round(3).to_string(index=False))
    print(f"Zapisano: {PLIK_ODPORNOSCI}")
    print(f"Zapisano: {PLIK_WRAZLIWOSCI}")


if __name__ == "__main__":
    main()

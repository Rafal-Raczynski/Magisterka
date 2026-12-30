"""Niezalezna walidacja liczb z rozdzialow 1-4 pracy (przeliczenie od danych zrodlowych).

Skrypt nie korzysta z wynikow modelu zapisanych w projekcie (wyniki/*.csv); estymuje
modele i scenariusze od nowa z tabel panelowych (a tabele panelowe sprawdza z plikami
surowymi). Kazde twierdzenie z tekstu jest porownywane z wartoscia przeliczona.
"""
import glob
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy.optimize import curve_fit
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

sys.stdout.reconfigure(encoding="utf-8")

KATALOG = Path(r"C:\Users\Rafał\Desktop\Magisterka")
MODEL = KATALOG / "Magisterka_Uporzadkowana" / "10_nowy_model"
TAB = MODEL / "dane_przetworzone" / "tabele_panelowe"
RAW = MODEL / "dane_surowe"

WYNIKI = []


def chk(rozdzial, opis, tekst, obliczone, tol=0.0, uwaga=""):
    """Porownuje wartosc z tekstu z przeliczona (tol = dopuszczalna roznica bezwzgledna)."""
    if isinstance(tekst, str) or isinstance(obliczone, str):
        ok = str(tekst) == str(obliczone)
    else:
        ok = abs(float(tekst) - float(obliczone)) <= tol + 1e-12
    WYNIKI.append(
        {
            "rozdzial": rozdzial,
            "opis": opis,
            "tekst": tekst,
            "przeliczone": obliczone if isinstance(obliczone, str) else round(float(obliczone), 6),
            "status": "OK" if ok else "ROZBIEZNOSC",
            "uwaga": uwaga,
        }
    )


def logit(p):
    p = p.clip(1e-6, 1 - 1e-6)
    return np.log(p / (1 - p))


def sigm(x):
    return 1 / (1 + np.exp(-x))


# ---------------------------------------------------------------- dane z tabel panelowych
samochody = pd.read_csv(TAB / "tabela_samochody_panel.csv")
ladowarki = pd.read_csv(TAB / "tabela_ladowarki_panel.csv")
pkb = pd.read_csv(TAB / "tabela_pkb_panel.csv")
ceny = pd.read_csv(TAB / "tabela_ceny_energii_i_paliw_panel.csv")
ludnosc = pd.read_csv(TAB / "tabela_ludnosc_panel.csv")

# ---------------------------------------------------------------- A. tabele panelowe vs dane surowe
# A1. ladowarki: Q4, AC+DC, z plikow surowych
wiersze = []
for kat in sorted(p for p in (RAW / "ladowarki").iterdir() if p.is_dir()):
    f = glob.glob(str(kat / "01_wszystkie_punkty" / "*.csv"))[0]
    d = pd.read_csv(f)
    d["okres"] = d.iloc[:, 0].astype(str).str.strip()
    d = d[d["okres"].str.endswith("Q4")]
    d["rok"] = d["okres"].str[:4].astype(int)
    d = d[d["rok"].between(2020, 2025)]
    for _, r in d.iterrows():
        wiersze.append((kat.name, r["rok"], float(r["AC"]) + float(r["DC"])))
raw_l = pd.DataFrame(wiersze, columns=["panstwo", "rok", "razem_raw"])
m = ladowarki.merge(raw_l, on=["panstwo", "rok"], how="outer", indicator=True)
roz = m[(m["_merge"] != "both") | ((m["punkty_ladowania_razem"] - m["razem_raw"]).abs() > 0.5)]
chk("tabele", "Punkty ladowania Q4 2020-2025: panel vs pliki EAFO (liczba rozbieznych wierszy)", 0, len(roz),
    uwaga=f"wierszy porownanych: {len(m)}")

# A2. ludnosc i PKB z plikow Eurostatu
lud_raw = pd.read_csv(RAW / "ludnosc" / "tps00001_linear.csv")
pl_lud = lud_raw[(lud_raw["geo"] == "Poland") & (lud_raw["TIME_PERIOD"] == 2025)]["OBS_VALUE"].iloc[0]
chk("tabele", "Ludnosc Polski 1.01.2025: panel vs Eurostat", pl_lud,
    ludnosc[(ludnosc.panstwo == "Polska") & (ludnosc.rok == 2025)]["ludnosc"].iloc[0])
pkb_raw = pd.read_csv(RAW / "pkb" / "nama_10_pc_linear.csv", usecols=["na_item", "unit", "geo", "TIME_PERIOD", "OBS_VALUE"])
pkb_raw = pkb_raw[
    (pkb_raw["na_item"] == "Gross domestic product at market prices")
    & (pkb_raw["unit"] == "Current prices, purchasing power standard (PPS, EU27 from 2020) per capita")
    & (pkb_raw["geo"] == "Poland")
]
chk("tabele", "PKB per capita PPS Polski 2025: panel vs Eurostat", pkb_raw[pkb_raw["TIME_PERIOD"] == 2025]["OBS_VALUE"].iloc[0],
    pkb[(pkb.panstwo == "Polska") & (pkb.rok == 2025)]["pkb_per_capita_pps"].iloc[0])
pl_pkb = pkb[pkb.panstwo == "Polska"].set_index("rok")["pkb_per_capita_pps"]
chk("tabele", "PKB Polski 2008-2025: panel vs Eurostat (maks. roznica)", 0,
    (pkb_raw.set_index("TIME_PERIOD")["OBS_VALUE"].reindex(pl_pkb.index) - pl_pkb).abs().max(), tol=0.05)

# A3. samochody: udzial EV w nowych rejestracjach = BEV% + PHEV% z plikow surowych
bledy = 0
porownane = 0
for kat in sorted(p for p in (RAW / "samochody").iterdir() if p.is_dir()):
    f = glob.glob(str(kat / "04_procent_nowych_rejestracji" / "*.csv"))[0]
    d = pd.read_csv(f)
    d.columns = [c.strip().lower() for c in d.columns]
    d["rok"] = pd.to_numeric(d["category"], errors="coerce")
    d = d.dropna(subset=["rok"])
    d["ev"] = pd.to_numeric(d["bev"], errors="coerce") + pd.to_numeric(d["phev"], errors="coerce")
    p = samochody[samochody.panstwo == kat.name].set_index("rok")["procent_ev_w_nowych_rejestracjach"]
    for _, r in d.iterrows():
        rok = int(r["rok"])
        if rok in p.index and pd.notna(r["ev"]):
            porownane += 1
            if abs(r["ev"] - p[rok]) > 0.005:
                bledy += 1
chk("tabele", "Udzial EV w nowych rejestracjach: panel vs pliki EAFO (rozbiezne wiersze)", 0, bledy,
    uwaga=f"porownane wiersze: {porownane}")

# ---------------------------------------------------------------- B. dane Polski 2025 (rozdz. 1, 2, 3, 4)
pl = samochody[samochody.panstwo == "Polska"].set_index("rok")
N25 = pl.loc[2025, "liczba_ev_we_flocie"]
chk("1,2,3,4", "Flota EV Polski 2025", 235300, N25)
chk("1,2,4", "BEV we flocie 2025", 118693, pl.loc[2025, "liczba_bev_we_flocie"])
chk("4", "PHEV we flocie 2025", 116607, pl.loc[2025, "liczba_phev_we_flocie"])
chk("4", "Udzial PHEV we flocie EV 2025 (%)", 49.6, 100 * pl.loc[2025, "liczba_phev_we_flocie"] / N25, tol=0.05)
chk("4", "Nowe rejestracje EV 2025 (liczba)", 77448, pl.loc[2025, "liczba_ev_w_nowych_rejestracjach"])
chk("4", "PHEV w nowych rejestracjach EV 2025", 34137, pl.loc[2025, "liczba_phev_w_nowych_rejestracjach"])
chk("4", "Udzial PHEV w nowych rejestracjach EV 2025 (%)", 44.1,
    100 * pl.loc[2025, "liczba_phev_w_nowych_rejestracjach"] / pl.loc[2025, "liczba_ev_w_nowych_rejestracjach"], tol=0.05)
chk("1,2,4", "Udzial EV w nowych rejestracjach 2025 (%)", 12.96, pl.loc[2025, "procent_ev_w_nowych_rejestracjach"], tol=0.005)
chk("2", "Udzial EV w nowych rejestracjach 2024 (%) - 'ok. 5,7%'", 5.7, pl.loc[2024, "procent_ev_w_nowych_rejestracjach"], tol=0.05)
chk("2,4", "Udzial EV w nowych rejestracjach 2023 (%) - 'ponad 6%', 'od 5,7 do 13,0'", 6.34, pl.loc[2023, "procent_ev_w_nowych_rejestracjach"], tol=0.005)
chk("2", "Udzial EV w nowych rejestracjach: BEV 2025 (%) - 2.1 wczesniej", 7.25, pl.loc[2025, "procent_bev_w_nowych_rejestracjach"], tol=0.005)
chk("2", "Flota EV 2023 'przekroczyla 90 tys.'", 1, int(pl.loc[2023, "liczba_ev_we_flocie"] > 90000), uwaga=f"{pl.loc[2023, 'liczba_ev_we_flocie']:.0f}")
chk("2", "Flota EV 2020 'kilkanascie tysiecy'", 1, int(10000 <= pl.loc[2020, "liczba_ev_we_flocie"] < 20000), uwaga=f"{pl.loc[2020, 'liczba_ev_we_flocie']:.0f}")
chk("2", "Flota EV 2008-2018 'nie przekraczala kilku tysiecy' (maks.)", 1,
    int(pl.loc[2008:2018, "liczba_ev_we_flocie"].fillna(0).max() < 10000), uwaga=f"maks. {pl.loc[2008:2018, 'liczba_ev_we_flocie'].max():.0f}")
chk("2", "Udzial EV w nowych rej. do 2019 'ponizej 1%' (maks.)", 1,
    int(pl.loc[2008:2019, "procent_ev_w_nowych_rejestracjach"].fillna(0).max() < 1), uwaga=f"maks. {pl.loc[2008:2019, 'procent_ev_w_nowych_rejestracjach'].max()}")
udz = pl.loc[2020:2023, "procent_ev_w_nowych_rejestracjach"]
chk("2", "Udzial 2020-2023 'stabilny, liniowy wzrost' (rosnacy)", 1, int(udz.is_monotonic_increasing), uwaga=str(list(udz.round(2))))

flota_ev_proc = samochody[samochody.rok == 2025].dropna(subset=["procent_ev_we_flocie"]).sort_values("procent_ev_we_flocie", ascending=False)
top = flota_ev_proc.set_index("panstwo")["procent_ev_we_flocie"]
chk("2", "Rys. 2.2 Norwegia 2025 'ok. 40%'", 40, top["Norwegia"], tol=0.5)
chk("2", "Rys. 2.2 Dania, Islandia, Szwecja 'w 16-23%' (min)", 16, min(top["Dania"], top["Islandia"], top["Szwecja"]), tol=0.5)
chk("2", "Rys. 2.2 Dania, Islandia, Szwecja 'w 16-23%' (max)", 23, max(top["Dania"], top["Islandia"], top["Szwecja"]), tol=0.5)
chk("1,2", "Udzial EV we flocie Polski 2025 (%) 'ok. 1,0%'", 1.0, top["Polska"], tol=0.05)
najnizsze = list(top.sort_values().index[:5])
chk("2", "Rys. 2.2 Polska 4. od konca; za nia tylko Bulgaria, Rumunia, Cypr", "Cypr,Rumunia,Bułgaria,Polska", ",".join(najnizsze[:4]))
chk("2", "Rys. 2.2 liczba panstw na wykresie", 33, len(top), uwaga="")

# Rejestracje: ladowarki Polski kwartalnie, rankingi, DC
kw = pd.read_csv(glob.glob(str(RAW / "ladowarki" / "Polska" / "01_wszystkie_punkty" / "*.csv"))[0])
kw["okres"] = kw.iloc[:, 0].astype(str).str.strip()
kw = kw.set_index("okres")
kw["razem"] = kw["AC"] + kw["DC"]
chk("2", "Punkty ladowania PL 2023 Q4 'ponad 6 tys.'", 6091, kw.loc["2023 Q4", "razem"])
chk("2", "Punkty ladowania PL 2025 Q1 'ponad 10 tys. na poczatku 2025'", 11034, kw.loc["2025 Q1", "razem"])
chk("2", "Punkty ladowania PL 2025 Q4 'ponad 14,5 tys.'", 14521, kw.loc["2025 Q4", "razem"])
chk("2", "'Wzgledem 2023 siec powiekszyla sie ponad dwukrotnie' (2025Q4/2023Q4)", 1, int(kw.loc["2025 Q4", "razem"] / kw.loc["2023 Q4", "razem"] > 2),
    uwaga=f"x{kw.loc['2025 Q4', 'razem'] / kw.loc['2023 Q4', 'razem']:.2f}")
chk("2", "Faza 1: 2020 Q1 'ok. 0,5 tys.'", 0.5, kw.loc["2020 Q1", "razem"] / 1000, tol=0.05)
chk("2", "Faza 1: 2020 Q4 'ok. 1,6 tys.'", 1.6, kw.loc["2020 Q4", "razem"] / 1000, tol=0.05)
chk("2", "Faza 1: od 2021 Q1 do 2022 Q2 'w granicach 2-3 tys.' (min)", 2.0, kw.loc["2021 Q1":"2022 Q2", "razem"].min() / 1000, tol=0.5)
chk("2", "Faza 1: od 2021 Q1 do 2022 Q2 'w granicach 2-3 tys.' (max)", 3.0, kw.loc["2021 Q1":"2022 Q2", "razem"].max() / 1000, tol=0.5)
chk("2", "Punkty ladowania PL: wzrost 2024 Q4 -> 2025 Q4 wg EAFO ('52%')", 52, 100 * (kw.loc["2025 Q4", "razem"] / kw.loc["2024 Q4", "razem"] - 1), tol=0.5)
chk("2", "Udzial DC w Polsce 2024 Q4 wg EAFO ('31%')", 31, 100 * kw.loc["2024 Q4", "DC"] / kw.loc["2024 Q4", "razem"], tol=0.5)
chk("2", "Udzial DC w Polsce 2025 Q4 wg EAFO ('42%')", 42, 100 * kw.loc["2025 Q4", "DC"] / kw.loc["2025 Q4", "razem"], tol=0.5)
chk("2", "Spadek w 2. polowie 2021 (Q2->Q3)", 1, int(kw.loc["2021 Q3", "razem"] < kw.loc["2021 Q2", "razem"]))
chk("2", "Od 2022 Q3 stale rosnie", 1, int(kw.loc["2022 Q3":"2025 Q4", "razem"].is_monotonic_increasing))

# Ranking Q4 2025 punktow (Rys. 2.5)
raw_q4 = raw_l[raw_l.rok == 2025].sort_values("razem_raw", ascending=False).reset_index(drop=True)
ac_dc = {}
for kat in (RAW / "ladowarki").iterdir():
    f = glob.glob(str(kat / "01_wszystkie_punkty" / "*.csv"))[0]
    d = pd.read_csv(f)
    d["okres"] = d.iloc[:, 0].astype(str).str.strip()
    r = d[d["okres"] == "2025 Q4"]
    ac_dc[kat.name] = (float(r["AC"].iloc[0]), float(r["DC"].iloc[0]))
wpl = list(raw_q4["panstwo"]).index("Polska") + 1
chk("2", "Rys. 2.5 pozycja Polski (Q4 2025)", 16, wpl)
chk("2", "Rys. 2.5 liczba panstw", 33, len(raw_q4))
chk("2", "Rys. 2.5 Holandia ('ok. 203 tys.')", 203, raw_q4.set_index("panstwo").loc["Holandia", "razem_raw"] / 1000, tol=0.5)
chk("2", "Rys. 2.5 Francja ('ok. 187 tys.')", 187, raw_q4.set_index("panstwo").loc["Francja", "razem_raw"] / 1000, tol=0.5)
chk("2", "Rys. 2.5 trzy pierwsze: Holandia, Niemcy, Francja", "Holandia,Niemcy,Francja", ",".join(raw_q4["panstwo"][:3]))
chk("2", "DC w Niemczech (%) - 25", 25, 100 * ac_dc["Niemcy"][1] / sum(ac_dc["Niemcy"]), tol=0.5)
chk("2", "DC we Francji (%) - 21", 21, 100 * ac_dc["Francja"][1] / sum(ac_dc["Francja"]), tol=0.5)
chk("2", "AC w Polsce (%) - 58", 58, 100 * ac_dc["Polska"][0] / sum(ac_dc["Polska"]), tol=0.5)
chk("2", "DC w Polsce (%) - 42", 42, 100 * ac_dc["Polska"][1] / sum(ac_dc["Polska"]), tol=0.5)
rr = raw_q4.set_index("panstwo")["razem_raw"]
chk("2", "Polska wyprzedza Czechy, Wegry, Slowacje", 1, int(all(rr["Polska"] > rr[x] for x in rr.index if x.startswith(("Czech", "W", "S")) and x not in ("Szwecja", "Szwajcaria", "Slowenia", "Słowenia", "Włochy", "Wielka_Brytania"))))

# ---------------------------------------------------------------- C. rozdzial 4 - modele
dane = (
    samochody[["panstwo", "rok", "procent_ev_w_nowych_rejestracjach"]]
    .merge(pkb, on=["panstwo", "rok"], how="left")
    .merge(ladowarki[["panstwo", "rok", "punkty_ladowania_na_100_tys_mieszkancow"]], on=["panstwo", "rok"], how="left")
    .merge(ceny[["panstwo", "rok", "relacja_kosztu_ev_do_benzyny"]], on=["panstwo", "rok"], how="left")
)
dane = dane.rename(
    columns={
        "procent_ev_w_nowych_rejestracjach": "udzial",
        "pkb_per_capita_pps": "pkb",
        "punkty_ladowania_na_100_tys_mieszkancow": "L",
        "relacja_kosztu_ev_do_benzyny": "K",
    }
)
dane["logit"] = logit(dane["udzial"] / 100)
dane["lnL"] = np.log1p(dane["L"].clip(lower=0))

S = dane[dane.rok.between(2020, 2025)].dropna(subset=["udzial", "pkb", "L"]).copy()
X = S.dropna(subset=["K"]).copy()
B = dane[dane.rok >= 2008].dropna(subset=["udzial", "pkb", "K"]).copy()


def dopasuj(d, cechy, klaster=True):
    panstwa = sorted(d["panstwo"].unique())
    dummies = pd.get_dummies(d["panstwo"], dtype=float).drop(columns=panstwa[0])
    x = sm.add_constant(pd.concat([d[cechy], dummies], axis=1), has_constant="add")
    if klaster:
        return sm.OLS(d["logit"], x).fit(cov_type="cluster", cov_kwds={"groups": d["panstwo"]}), panstwa
    return sm.OLS(d["logit"], x).fit(), panstwa


def macierz(d, panstwa, cechy, kolumny):
    dummies = pd.get_dummies(d["panstwo"], dtype=float)
    dummies = dummies.reindex(columns=panstwa[1:], fill_value=0)
    return sm.add_constant(pd.concat([d[cechy], dummies], axis=1), has_constant="add").reindex(columns=kolumny, fill_value=0)


chk("4", "Prob scenariuszowa: obserwacje", 171, len(S))
chk("4", "Prob scenariuszowa: panstwa", 30, S.panstwo.nunique())
chk("4", "Prob scenariuszowa: panstwa z kompletem 6 lat", 26, int((S.groupby("panstwo").size() == 6).sum()))
chk("4", "Prob rozszerzona: obserwacje", 154, len(X))
chk("4", "Prob rozszerzona: panstwa", 27, X.panstwo.nunique())
chk("4", "Prob podstawowa: obserwacje", 431, len(B))
chk("4", "Prob podstawowa: panstwa", 28, B.panstwo.nunique())
chk("4", "Zbior 33 panstw 2020-2025: obserwacje", 198, len(ladowarki))
chk("4", "Obserwacji z brakiem punktow ladowania w tabeli ladowarek (198)", 8, int(ladowarki["punkty_ladowania_razem"].isna().sum()))
chk("4", "Udzial EV = 0 w probie (logit z przycieciem 1e-6)", 0, int((S["udzial"] <= 0).sum()))

mS, pS = dopasuj(S, ["pkb", "lnL"])
mX, pX = dopasuj(X, ["pkb", "K", "lnL"])
mB, pB = dopasuj(B, ["pkb", "K"])
tab44 = {
    "Podstawowy": (mB, {"const": (-20.276, 3.000), "pkb": (0.354, 0.097), "K": (6.363, 4.504)}, 0.569, {"K": 0.158}),
    "Rozszerzony": (mX, {"const": (-5.947, 0.395), "pkb": (0.052, 0.008), "K": (0.319, 0.504), "lnL": (0.418, 0.052)}, 0.954, {"K": 0.527}),
    "Scenariuszowy": (mS, {"const": (-5.655, 0.441), "pkb": (0.038, 0.008), "lnL": (0.506, 0.070)}, 0.940, {}),
}
for nazwa, (mod, tekst, r2, pv) in tab44.items():
    for zm, (b, se) in tekst.items():
        skala = 1000 if zm == "pkb" else 1
        chk("4", f"Tab. 4.4 {nazwa}: wsp. {zm}", b, mod.params[zm] * skala, tol=0.0005 + 0.0000001)
        chk("4", f"Tab. 4.4 {nazwa}: blad std {zm}", se, mod.bse[zm] * skala, tol=0.0005)
    chk("4", f"Tab. 4.4 {nazwa}: R2", r2, mod.rsquared, tol=0.0005)
    for zm, p in pv.items():
        chk("4", f"Tab. 4.4 {nazwa}: p({zm})", p, mod.pvalues[zm], tol=0.0005)
    for zm in tekst:
        if zm not in pv:
            chk("4", f"Tab. 4.4 {nazwa}: p({zm}) < 0,001", 1, int(mod.pvalues[zm] < 0.001), uwaga=f"p={mod.pvalues[zm]:.2e}")
chk("4", "Wsp. PKB w skali 1 PPS (model scen.)", 0.0000378, mS.params["pkb"], tol=0.00000005)
chk("4", "Iloraz szans przy +1000 PPS ('ok. 1,04')", 1.04, np.exp(mS.params["pkb"] * 1000), tol=0.005)
chk("4", "Podwojenie punktow: 0,506*ln2 ('ok. 0,35')", 0.35, mS.params["lnL"] * np.log(2), tol=0.005)
chk("4", "Podwojenie punktow: iloraz szans ('ok. 1,4')", 1.4, np.exp(mS.params["lnL"] * np.log(2)), tol=0.03)
chk("4", "Korelacja PKB z ln(1+L) w probie scen.", 0.61, S["pkb"].corr(S["lnL"]), tol=0.005)


def r2_ols(y, x):
    b = np.linalg.lstsq(x, y, rcond=None)[0]
    e = y - x @ b
    return 1 - e @ e / ((y - y.mean()) @ (y - y.mean()))


xs = macierz(S, pS, ["pkb", "lnL"], mS.params.index).to_numpy()
ys = S["logit"].to_numpy()
efekty_idx = [0, *range(3, xs.shape[1])]
chk("4", "R2 samych efektow panstw (probka scen.)", 0.81, r2_ols(ys, xs[:, efekty_idx]), tol=0.005)
g = S.groupby("panstwo")
yw = (S["logit"] - g["logit"].transform("mean")).to_numpy()
xw = np.column_stack([(S[z] - g[z].transform("mean")).to_numpy() for z in ["pkb", "lnL"]])
chk("4", "R2 within (probka scen.)", 0.68, r2_ols(yw, xw), tol=0.005)

# efekt stale Polski i dopasowanie 2025, Holandia
xs_df = macierz(S, pS, ["pkb", "lnL"], mS.params.index)
S["dop"] = sigm(mS.predict(xs_df)) * 100
chk("4", "Wartosc dopasowana modelu dla Polski 2025 ('10,0%')", 10.0, S[(S.panstwo == "Polska") & (S.rok == 2025)]["dop"].iloc[0], tol=0.05)
nl = S[(S.panstwo == "Holandia") & (S.rok == 2025)].iloc[0]
chk("4", "Holandia 2025 obserwowany udzial ('59,1%')", 59.1, nl["udzial"], tol=0.05)
chk("4", "Holandia 2025 dopasowany ('51,6%')", 51.6, nl["dop"], tol=0.05)

# statystyki opisowe zmiennej L (4.2) - dla panstw z kompletem zmiennych w 2025 r. (probka wykresu 4.2)
L25 = S[S.rok == 2025].set_index("panstwo")["L"]
chk("4", "Liczba panstw w probie 2025 ('29 panstw')", 29, len(L25))
chk("4", "L 2025 Malta ('19,7')", 19.7, L25["Malta"], tol=0.05)
chk("4", "L 2025 Holandia ('1124,1')", 1124.1, L25["Holandia"], tol=0.05)
chk("4", "L 2025 Polska ('39,8' / '39,79')", 39.79, L25["Polska"], tol=0.005)
chk("4", "Mediana L 2025 ('119')", 119, L25.median(), tol=0.5)
chk("4", "Ilu panstw ma mniej niz Polska ('tylko dwa')", 2, int((L25 < L25["Polska"]).sum()))
chk("4", "Rozstep L max/min ('ponad piecdziesieciokrotnie')", 1, int(L25.max() / L25.min() > 50), uwaga=f"x{L25.max() / L25.min():.1f}")

# relacja kosztu 2025 Polska
chk("4", "Relacja kosztu EV/benzyna Polska 2025 ('0,483')", 0.483, ceny[(ceny.panstwo == "Polska") & (ceny.rok == 2025)]["relacja_kosztu_ev_do_benzyny"].iloc[0], tol=0.0005)
k_pl = ceny[(ceny.panstwo == "Polska") & (ceny.rok == 2025)].iloc[0]
chk("4", "Relacja = (18*cena_energii)/(7*cena_benzyny)", k_pl["relacja_kosztu_ev_do_benzyny"], 18 * k_pl["cena_energii_eur_kwh"] / (7 * k_pl["cena_benzyny_eur_litr"]), tol=1e-6)
chk("4", "Norwegia bez relacji kosztu (brak w probie rozszerzonej)", 1, int("Norwegia" not in set(X.panstwo)))

# ---- walidacja historyczna (tab. 4.5)
def walidacja(d, cechy):
    uczace = d[d.rok <= 2023]
    test = d[d.rok >= 2024]
    mod, pan = dopasuj(uczace, cechy, klaster=False)
    xt = macierz(test, pan, cechy, mod.params.index)
    prog = sigm(mod.predict(xt)) * 100
    y = test["udzial"]
    return {"R2": r2_score(y, prog), "MAE": mean_absolute_error(y, prog), "RMSE": mean_squared_error(y, prog) ** 0.5, "n": len(test)}


B2 = dane[dane.rok.between(2020, 2025)].dropna(subset=["udzial", "pkb", "K"]).copy()
walid = {
    "Podstawowy (PKB, K), proba podstawowa": (walidacja(B2, ["pkb", "K"]), (0.629, 7.15, 10.99, 54)),
    "Rozszerzony (PKB, K, lnL), proba wspolna": (walidacja(X, ["pkb", "K", "lnL"]), (0.805, 5.44, 7.88, 53)),
    "Scenariuszowy (PKB, lnL), proba wspolna": (walidacja(X, ["pkb", "lnL"]), (0.820, 5.26, 7.58, 53)),
    "Scenariuszowy (PKB, lnL), proba pelna": (walidacja(S, ["pkb", "lnL"]), (0.782, 6.66, 10.25, 58)),
}
for nazwa, (w, t) in walid.items():
    chk("4", f"Tab. 4.5 {nazwa}: R2 test", t[0], w["R2"], tol=0.0005)
    chk("4", f"Tab. 4.5 {nazwa}: MAE", t[1], w["MAE"], tol=0.005)
    chk("4", f"Tab. 4.5 {nazwa}: RMSE", t[2], w["RMSE"], tol=0.005)
    chk("4", f"Tab. 4.5 {nazwa}: obserwacje testowe", t[3], w["n"])

# ---- scenariusze wejsciowe (4.5)
plp = dane[dane.panstwo == "Polska"].dropna(subset=["pkb"])
PKB25 = plp[plp.rok == 2025]["pkb"].iloc[0]
chk("4", "PKB Polski 2025 ('33 816,5')", 33816.5, PKB25, tol=0.05)
okna = {"ostrozny": (2008, 2025), "bazowy": (2015, 2025), "przyspieszony": (2020, 2025)}
mnoz = {"ostrozny": 0.75, "bazowy": 1.0, "przyspieszony": 1.25}
b_s = {}
for s, (a, z) in okna.items():
    d = plp[plp.rok.between(a, z)]
    b_s[s] = np.polyfit(d["rok"], d["pkb"], 1)[0]
chk("4", "Przyrost PKB ostrozny ('1 075,00')", 1075.00, b_s["ostrozny"], tol=0.005)
chk("4", "Przyrost PKB bazowy ('1 460,78')", 1460.78, b_s["bazowy"], tol=0.005)
chk("4", "Przyrost PKB przyspieszony ('1 904,91')", 1904.91, b_s["przyspieszony"], tol=0.005)
for s, t in zip(okna, (49942, 55728, 62390)):
    chk("4", f"PKB w 2040 {s}", t, PKB25 + b_s[s] * 15, tol=0.5)
chk("4", "Zakres rocznego przyrostu PKB w tekscie 4.4.1 ('od 1 075 do 1 905')", 1905, b_s["przyspieszony"], tol=0.5)

lp = ladowarki[(ladowarki.panstwo == "Polska")].dropna(subset=["punkty_ladowania_na_100_tys_mieszkancow"])


def logist(t, K, r, t0):
    return K / (1 + np.exp(-r * (t - t0)))


par, _ = curve_fit(logist, lp["rok"], lp["punkty_ladowania_na_100_tys_mieszkancow"], p0=[300, 0.5, 2028],
                   bounds=([50, 0.01, 2010], [10000, 3, 2050]), maxfev=100000)
par2, _ = curve_fit(logist, lp["rok"], lp["punkty_ladowania_na_100_tys_mieszkancow"], p0=[150, 0.8, 2026],
                    bounds=([50, 0.01, 2010], [10000, 3, 2050]), maxfev=100000)
chk("4", "Parametry krzywej: stabilnosc rozwiazania (inny start)", 0, float(np.abs(par - par2).max()), tol=1e-3)
chk("4", "Krzywa logistyczna K ('238,9')", 238.9, par[0], tol=0.05)
chk("4", "Krzywa logistyczna r ('0,499')", 0.499, par[1], tol=0.0005)
chk("4", "Krzywa logistyczna t0 ('2028,2')", 2028.2, par[2], tol=0.05)
L25pl = L25["Polska"]
lata = np.arange(2026, 2041)
prz = logist(lata, *par) - logist(2025, *par)
prz = np.maximum(prz, 0)
sciezki = {}
for s in okna:
    Lt = L25pl + mnoz[s] * prz
    pk = PKB25 + b_s[s] * (lata - 2025)
    sciezki[s] = pd.DataFrame({"rok": lata, "pkb": pk, "L": Lt})
    sciezki[s]["lnL"] = np.log1p(sciezki[s]["L"])
for s, t in zip(okna, (189, 238, 288)):
    chk("4", f"Tab. 4.7 punkty ladowania w 2040 {s}", t, sciezki[s].loc[sciezki[s].rok == 2040, "L"].iloc[0], tol=0.5)
asympt = {s: L25pl + mnoz[s] * (par[0] - logist(2025, *par)) for s in okna}
for s, t in zip(okna, (189, 239, 288)):
    chk("4", f"Poziom nasycenia w scenariuszu {s} (tekst 4.5.1: 189/239/288)", t, asympt[s], tol=0.5,
        uwaga="po zaokragleniu 189/239/289" if s == "przyspieszony" else "")
chk("4", "L bazowy 2030 ('169,2')", 169.2, sciezki["bazowy"].loc[sciezki["bazowy"].rok == 2030, "L"].iloc[0], tol=0.05)
chk("4", "L bazowy 2035 ('231')", 231, sciezki["bazowy"].loc[sciezki["bazowy"].rok == 2035, "L"].iloc[0], tol=0.5)
chk("4", "L bazowy 2040 ('238')", 238, sciezki["bazowy"].loc[sciezki["bazowy"].rok == 2040, "L"].iloc[0], tol=0.5)
chk("4", "L 2025 -> 2030 'ponad czterokrotnie'", 1, int(sciezki["bazowy"].loc[sciezki["bazowy"].rok == 2030, "L"].iloc[0] / L25pl > 4))

# prognozy udzialu
xcols = mS.params.index
udzialy = {}
for s in okna:
    d = sciezki[s].copy()
    d["panstwo"] = "Polska"
    xx = macierz(d, pS, ["pkb", "lnL"], xcols)
    d["p"] = sigm(mS.predict(xx)) * 100
    udzialy[s] = d
tab48 = {
    2026: (11.9, 12.5, 13.1),
    2030: (20.1, 23.2, 26.4),
    2035: (26.3, 31.7, 37.7),
    2040: (30.8, 38.4, 46.8),
}
for rok, vals in tab48.items():
    for s, v in zip(okna, vals):
        chk("4", f"Tab. 4.8 udzial EV {rok} {s}", v, udzialy[s].loc[udzialy[s].rok == rok, "p"].iloc[0], tol=0.05)
pb = udzialy["bazowy"].set_index("rok")["p"]
chk("4", "Wzrost udzialu 2025->2040 bazowy 'okolo trzykrotnie' (38,4/12,96)", 3.0, pb[2040] / 12.96, tol=0.1)
chk("4", "Rozpietosc 2030 'ok. 6 p.p.'", 6, udzialy["przyspieszony"].set_index("rok")["p"][2030] - udzialy["ostrozny"].set_index("rok")["p"][2030], tol=0.5)
chk("4", "Rozpietosc 2040 '16 p.p.'", 16, udzialy["przyspieszony"].set_index("rok")["p"][2040] - udzialy["ostrozny"].set_index("rok")["p"][2040], tol=0.05)

# dekompozycja
sb = sciezki["bazowy"].set_index("rok")
b1, b2 = mS.params["pkb"], mS.params["lnL"]
l25 = np.log1p(L25pl)
for (a, z), (tl, tp) in {(2025, 2030): (72, 28), (2025, 2040): (52, 48)}.items():
    dl = b2 * (sb.loc[z, "lnL"] - l25)
    dp = b1 * (sb.loc[z, "pkb"] - PKB25)
    chk("4", f"Udzial ladowarek w przyroscie logitu {a}-{z} (%)", tl, 100 * dl / (dl + dp), tol=0.5)
dl = b2 * (sb.loc[2040, "lnL"] - sb.loc[2035, "lnL"])
dp = b1 * (sb.loc[2040, "pkb"] - sb.loc[2035, "pkb"])
chk("4", "Po 2035: udzial ladowarek w przyroscie logitu (tekst: 'niemal wylacznie PKB')", 0, 100 * dl / (dl + dp), tol=15,
    uwaga="wartosc informacyjna")

# robustnosc (tab. 4.6)
rob = {"brak": (0.506, 38.4, 171), "Norwegia": (0.468, 40.5, 165), "Holandia": (0.509, 37.9, 165), "Dania": (0.502, 37.8, 165),
       "Szwecja": (0.507, 38.3, 165), "Finlandia": (0.501, 37.9, 165), "Luksemburg": (0.513, 38.0, 165)}
for kraj, (wl, w40, n) in rob.items():
    d = S if kraj == "brak" else S[S.panstwo != kraj]
    mod, pan = dopasuj(d, ["pkb", "lnL"], klaster=False)
    dd = sciezki["bazowy"][sciezki["bazowy"].rok == 2040].copy()
    dd["panstwo"] = "Polska"
    xx = macierz(dd, pan, ["pkb", "lnL"], mod.params.index)
    chk("4", f"Tab. 4.6 {kraj}: wsp. ln(1+L)", wl, mod.params["lnL"], tol=0.0005)
    chk("4", f"Tab. 4.6 {kraj}: udzial 2040", w40, float(sigm(mod.predict(xx)).iloc[0] * 100), tol=0.05)
    chk("4", f"Tab. 4.6 {kraj}: obserwacje", n, len(d))

# test kroczacy
rows = []
Xk = S.dropna(subset=["K"])
for rb in (2022, 2023, 2024):
    uczace = Xk[Xk.rok <= rb]
    mod, pan = dopasuj(uczace, ["pkb", "lnL"], klaster=False)

    def pred(d):
        return float(mod.predict(macierz(d, pan, ["pkb", "lnL"], mod.params.index)).iloc[0])

    bazowy = Xk[(Xk.panstwo == "Polska") & (Xk.rok == rb)]
    testowy = Xk[(Xk.panstwo == "Polska") & (Xk.rok == rb + 1)]
    reszta = float(bazowy["logit"].iloc[0]) - pred(bazowy)
    rows.append((rb + 1, float(testowy["udzial"].iloc[0]), sigm(pred(testowy)) * 100, sigm(pred(testowy) + reszta) * 100))
kr = pd.DataFrame(rows, columns=["rok", "rzecz", "bez", "z_korekta"])
for (rok, rz, pr), (_, r) in zip([(2023, 6.34, 5.95), (2024, 5.70, 8.23), (2025, 12.96, 9.21)], kr.iterrows()):
    chk("4", f"Test kroczacy {rok}: rzeczywisty", rz, r["rzecz"], tol=0.005)
    chk("4", f"Test kroczacy {rok}: prognoza", pr, r["bez"], tol=0.005)
chk("4", "Test kroczacy MAE bez korekty ('2,22')", 2.22, (kr["bez"] - kr["rzecz"]).abs().mean(), tol=0.005)
chk("4", "Test kroczacy RMSE bez korekty ('2,62')", 2.62, np.sqrt(((kr["bez"] - kr["rzecz"]) ** 2).mean()), tol=0.005)
chk("4", "Test kroczacy MAE z korekta ('3,06')", 3.06, (kr["z_korekta"] - kr["rzecz"]).abs().mean(), tol=0.005)

# ---------------------------------------------------------------- D. flota
def czytaj_gus(plik):
    g = pd.read_csv(plik, sep=";", encoding="utf-8")
    g = g.iloc[0, 2:].dropna()
    g.index = [int(str(i).split(";")[1]) for i in g.index]
    return g.astype(float)


gus_stary = czytaj_gus(RAW / "rejestracje_i_flota" / "TRAN_1733_CTAB_20260913121634.csv")
gus = czytaj_gus(RAW / "rejestracje_i_flota" / "BDL_32561_samochody_osobowe_Polska_1999_2025_pobrano_20261230.csv")
chk("4", "GUS 1999-2024: nowy plik BDL zgodny z eksportem TRAN_1733 (maks. roznica)", 0, float((gus.loc[:2024] - gus_stary).abs().max()))
chk("4", "GUS flota 2023 ('27,23 mln')", 27.23, gus[2023] / 1e6, tol=0.005)
chk("4", "GUS flota 2024 ('22,95 mln' / 22 951 213)", 22951213, gus[2024])
chk("4", "GUS flota 2025 ('24 356 010' / '24,36 mln')", 24356010, gus[2025])
chk("4", "Wzrost floty w 2025 ('1,40 mln')", 1.40, (gus[2025] - gus[2024]) / 1e6, tol=0.005)
chk("4", "Wzrost floty w 2025 ('6,1%')", 6.1, 100 * (gus[2025] / gus[2024] - 1), tol=0.05)
chk("4", "Spadek 2024 ('4,28 mln')", 4.28, (gus[2023] - gus[2024]) / 1e6, tol=0.005)
chk("4", "Spadek 2024 ('15,7%')", 15.7, 100 * (gus[2023] - gus[2024]) / gus[2023], tol=0.05)
chk("4", "GUS 2018-2023: srednio 0,76 mln rocznie", 0.76, (gus[2023] - gus[2018]) / 5 / 1e6, tol=0.005)

R = pl.loc[2020:2024, "szacowana_liczba_wszystkich_nowych_rejestracji"]
for rok, t in zip(range(2020, 2025), (427, 448, 419, 475, 552)):
    chk("4", f"Nowe rejestracje (oszac.) {rok} [tys.]", t, R[rok] / 1000, tol=0.5)
a, b0 = np.polyfit(R.index, R.values, 1)
chk("4", "Nachylenie trendu rejestracji ('27,6 tys./rok')", 27.6, a / 1000, tol=0.05)
Rt = pd.Series({t: a * t + b0 for t in range(2025, 2041)})
for rok, t in ((2025, 547), (2030, 685), (2035, 823), (2040, 961)):
    chk("4", f"Tab. 4.9 R_t {rok} [tys.]", t, Rt[rok] / 1000, tol=0.5)
F = {2024: float(gus[2024]), 2025: float(gus[2025])}
for t in range(2026, 2041):
    F[t] = F[t - 1] + Rt[t]
F = pd.Series(F)
for rok, t in ((2025, 24.36), (2030, 27.51), (2035, 31.35), (2040, 35.87)):
    chk("4", f"Tab. 4.9 flota calkowita {rok} [mln]", t, F[rok] / 1e6, tol=0.005)
chk("4", "Srednio 0,77 mln/rok 2025-2040", 0.77, (F[2040] - F[2025]) / 15 / 1e6, tol=0.005)
R25eafo = pl.loc[2025, "szacowana_liczba_wszystkich_nowych_rejestracji"]
chk("4", "Rejestracje 2025 wg EAFO ('598 tys.')", 598, R25eafo / 1000, tol=0.5)
chk("4", "Wzrost floty 2025 wiekszy niz nowe rejestracje ('okolo 0,6 mln' rejestracji)", 0.6, R25eafo / 1e6, tol=0.05)
chk("4", "Trend vs EAFO 2025 ('o 8% nizsza')", 8, 100 * (1 - Rt[2025] / R25eafo), tol=0.5)
chk("4", "Wzrost rejestracji 2025->2040 ('76%')", 76, 100 * (Rt[2040] / Rt[2025] - 1), tol=0.5)
pop25 = float(ludnosc[(ludnosc.panstwo == "Polska") & (ludnosc.rok == 2025)]["ludnosc"].iloc[0])
chk("4", "Ludnosc 1.01.2025 ('36,5 mln')", 36.5, pop25 / 1e6, tol=0.05)
chk("4", "Samochody na 1000 mieszk. 2040 ('983')", 983, F[2040] / pop25 * 1000, tol=0.5)
chk("4", "Samochody na 1000 mieszk. 2025 ('667')", 667, gus[2025] / pop25 * 1000, tol=0.5)
chk("4", "Samochody na 1000 mieszk. 2024 ('629')", 629, gus[2024] / pop25 * 1000, tol=0.5)
chk("4", "Wzrost wskaznika 2025->2040 ('o 47%')", 47, 100 * (F[2040] / gus[2025] - 1), tol=0.5)

p_s = {s: udzialy[s].set_index("rok")["p"] for s in okna}


def flota_ev(s, Rseries):
    N = {2025: float(N25)}
    for t in range(2026, 2041):
        N[t] = N[t - 1] + Rseries[t] * p_s[s][t] / 100
    return pd.Series(N)


NEV = {s: flota_ev(s, Rt) for s in okna}
t410 = {2030: (0.748, 0.808, 0.870), 2035: (1.679, 1.913, 2.164), 2040: (2.996, 3.535, 4.125)}
sh410 = {2030: (2.7, 2.9, 3.2), 2035: (5.4, 6.1, 6.9), 2040: (8.4, 9.9, 11.5)}
for rok in t410:
    for s, v, sv in zip(okna, t410[rok], sh410[rok]):
        chk("4", f"Tab. 4.10 flota EV {rok} {s} [mln]", v, NEV[s][rok] / 1e6, tol=0.0005)
        chk("4", f"Tab. 4.10 udzial we flocie {rok} {s} [%]", sv, 100 * NEV[s][rok] / F[rok], tol=0.05)
chk("4", "Flota EV 2025 jako % floty calkowitej GUS ('0,97%')", 0.97, 100 * N25 / F[2025], tol=0.005)
chk("4", "Bazowy: wzrost floty EV 2025->2040 ('ok. 15-krotnie')", 15, NEV["bazowy"][2040] / N25, tol=0.1)
chk("4", "Rozpietosc floty EV 2040 ('1,13 mln')", 1.13, (NEV["przyspieszony"][2040] - NEV["ostrozny"][2040]) / 1e6, tol=0.005)
nowe = pl.loc[2020:2025, "liczba_ev_w_nowych_rejestracjach"].sum()
chk("4", "Nowe rejestracje EV 2020-2025 ('185 tys.')", 185, nowe / 1000, tol=0.5)
chk("4", "... jako % floty EV 2025 ('79%')", 79, 100 * nowe / N25, tol=0.5)
dfl = N25 - pl.loc[2019, "liczba_ev_we_flocie"]
chk("4", "Wzrost floty EV 2019-2025 ('228 tys.')", 228, dfl / 1000, tol=0.5)
chk("4", "Wzrost floty vs nowe rej. ('o 23% wiecej')", 23, 100 * (dfl / nowe - 1), tol=0.5)
chk("4", "Nowe rej. jako % wzrostu floty ('ok. 19%' w 4.8.2: czesc niezwiazana z nowymi rej.)", 19, 100 * (dfl - nowe) / dfl, tol=0.5)

# wrazliwosc na zalozenie o rejestracjach
Rconst = {"547": pd.Series(Rt[2025], index=range(2025, 2041)), "598": pd.Series(R25eafo, index=range(2025, 2041))}
t411 = {"ostrozny": (3.00, 2.13, 2.31), "bazowy": (3.53, 2.49, 2.70), "przyspieszony": (4.13, 2.88, 3.12)}
t414 = {"ostrozny": (8.9, 6.3, 6.8), "bazowy": (10.5, 7.4, 8.0), "przyspieszony": (12.3, 8.5, 9.3)}
e_pojazd = 15000 / 100 * 18 * 1.10
chk("4", "Zuzycie na pojazd e = 2970 kWh", 2970, e_pojazd, tol=0.5)
chk("4", "Bez strat ladowania 2700 kWh", 2700, 15000 / 100 * 18, tol=0.5)
for s in okna:
    n547 = flota_ev(s, Rconst["547"])[2040]
    n598 = flota_ev(s, Rconst["598"])[2040]
    for lab, v, n in (("trend", t411[s][0], NEV[s][2040]), ("547", t411[s][1], n547), ("598", t411[s][2], n598)):
        chk("4", f"Tab. 4.11 flota EV 2040 {s} {lab} [mln]", v, n / 1e6, tol=0.005)
    for lab, v, n in (("trend", t414[s][0], NEV[s][2040]), ("547", t414[s][1], n547), ("598", t414[s][2], n598)):
        chk("4", f"Tab. 4.14 energia 2040 {s} {lab} [TWh]", v, n * e_pojazd / 1e9, tol=0.05)
chk("4", "Flota calkowita 2040 przy stalych rej. 547 tys. ('32,6 mln')", 32.6, (F[2025] + 15 * Rt[2025]) / 1e6, tol=0.05)
chk("4", "... na 1000 mieszkancow ('892')", 892, (F[2025] + 15 * Rt[2025]) / pop25 * 1000, tol=0.5)
for s in okna:
    n547 = flota_ev(s, Rconst["547"])[2040]
    n598 = flota_ev(s, Rconst["598"])[2040]
    chk("4", f"Spadek floty EV przy 547 tys. {s} (zakres w tekscie 29-30%)", 29.5, 100 * (1 - n547 / NEV[s][2040]), tol=1.0)
    chk("4", f"Spadek floty EV przy 598 tys. {s} (zakres w tekscie 23-24%)", 23.5, 100 * (1 - n598 / NEV[s][2040]), tol=1.0)
nb547 = flota_ev("bazowy", Rconst["547"])[2040]
chk("4", "Bazowy: roznica zalozenie vs trend ('1,05 mln')", 1.05, (NEV["bazowy"][2040] - nb547) / 1e6, tol=0.01)

# ---------------------------------------------------------------- E. energia
t413 = {2030: (2.22, 2.40, 2.58), 2035: (4.99, 5.68, 6.43), 2040: (8.90, 10.50, 12.25)}
chk("4", "Tab. 4.13 energia 2025 ('0,70')", 0.70, N25 * e_pojazd / 1e9, tol=0.005)
for rok, vals in t413.items():
    for s, v in zip(okna, vals):
        chk("4", f"Tab. 4.13 energia {rok} {s} [TWh]", v, NEV[s][rok] * e_pojazd / 1e9, tol=0.005)
chk("4", "Energia: wzrost 2025->2040 bazowy ('ok. 15-krotnie')", 15, NEV["bazowy"][2040] * e_pojazd / 1e9 / (N25 * e_pojazd / 1e9), tol=0.1)
chk("4", "Rozpietosc energii 2040 ('3,4 TWh')", 3.4, (NEV["przyspieszony"][2040] - NEV["ostrozny"][2040]) * e_pojazd / 1e9, tol=0.05)
przyr = [(NEV[s][2040] - NEV[s][2039]) * e_pojazd / 1e9 for s in okna]
chk("4", "Roczny przyrost energii pod koniec okresu min ('0,9 TWh')", 0.9, min(przyr), tol=0.05)
chk("4", "Roczny przyrost energii pod koniec okresu max ('1,3 TWh')", 1.3, max(przyr), tol=0.05)
for s, v in zip(okna, (8.5, 10.0, 11.6)):
    sr = (NEV[s][2039] + NEV[s][2040]) / 2
    chk("4", f"Srednia flota w 2040: energia {s}", v, sr * e_pojazd / 1e9, tol=0.05)
    chk("4", f"... obnizenie vs koniec roku {s} (ok. 5%)", 5, 100 * (1 - sr / NEV[s][2040]), tol=0.7)

# tab. 4.15
for s, (a1, a2, a3, a4) in {"ostrozny": (30.8, 3.00, 8.4, 8.9), "bazowy": (38.4, 3.53, 9.9, 10.5), "przyspieszony": (46.8, 4.13, 11.5, 12.3)}.items():
    chk("4", f"Tab. 4.15 {s}: udzial EV 2040", a1, p_s[s][2040], tol=0.05)
    chk("4", f"Tab. 4.15 {s}: flota EV 2040", a2, NEV[s][2040] / 1e6, tol=0.005)
    chk("4", f"Tab. 4.15 {s}: udzial we flocie", a3, 100 * NEV[s][2040] / F[2040], tol=0.05)
    chk("4", f"Tab. 4.15 {s}: energia 2040", a4, NEV[s][2040] * e_pojazd / 1e9, tol=0.05)
chk("4", "Przedzial bazowy flota EV '2,5-3,5 mln'", 2.5, nb547 / 1e6, tol=0.02)
chk("4", "Przedzial bazowy energia '7,4-10,5 TWh'", 7.4, nb547 * e_pojazd / 1e9, tol=0.05)

# ---------------------------------------------------------------- F. rozdzial 3 (arytmetyka)
chk("3", "235 tys. / 1 mln = 'okolo 24%' (cel PRE 2016)", 24, 100 * N25 / 1e6, tol=0.5)
chk("3", "235 tys. / 363 483 = '65%' (Krajowe ramy)", 65, 100 * N25 / 363483, tol=0.5)
chk("3", "Zakres KPEiK 2040: 3,0-4,3 mln (3013 / 4257)", 3.0, 3.013, tol=0.05)
chk("3", "Zakres KPEiK 2040 max", 4.3, 4.257, tol=0.05)
chk("3", "KPEiK 2025: 209-243 tys.; flota 235 tys. mieści się w zakresie", 1, int(209000 <= N25 <= 243000))

# ---------------------------------------------------------------- G. dodatkowe kontrole
# p-value relacji kosztu w modelu rozszerzonym estymowanym na danych treningowych 2020-2023
ucz = X[X.rok <= 2023]
m_klast, _ = dopasuj(ucz, ["pkb", "K", "lnL"], klaster=True)
m_zwykly, _ = dopasuj(ucz, ["pkb", "K", "lnL"], klaster=False)
chk("4", "p(K) w modelu treningowym 2020-2023 ('0,351') - bledy klastrowane", 0.351, m_klast.pvalues["K"], tol=0.0005,
    uwaga=f"bledy zwykle: p={m_zwykly.pvalues['K']:.3f}")

# aktualizacja EAFO: stara flota 2025 z archiwum
arch = glob.glob(str(MODEL / "dane_surowe_archiwum" / "2026-09-12_samochody_Polska" / "01_calkowita_flota" / "*.csv"))[0]
da = pd.read_csv(arch)
da.columns = [c.strip().lower() for c in da.columns]
stara = float(da[da["category"] == 2025]["bev"].iloc[0] + da[da["category"] == 2025]["phev"].iloc[0])
chk("4,2", "Stara flota EV 2025 w archiwum (202 955)", 202955, stara)
chk("4", "Zmiana floty EV 2025 po aktualizacji ('+16%')", 16, 100 * (N25 / stara - 1), tol=0.5)

# ceny: Polska 2025 z plikow surowych
pr = pd.read_csv(RAW / "ceny_energii_i_paliw" / "nrg_pc_204_linear.csv",
                 usecols=["nrg_cons", "tax", "currency", "geo", "TIME_PERIOD", "OBS_VALUE"])
pr = pr[(pr["nrg_cons"] == "Consumption from 2 500 kWh to 4 999 kWh - band DC") & (pr["tax"] == "All taxes and levies included")
        & (pr["currency"] == "Euro") & (pr["geo"] == "Poland") & (pr["TIME_PERIOD"].astype(str).str.startswith("2025"))]
cena_pradu = pr["OBS_VALUE"].mean()
ceny_pl = ceny[(ceny.panstwo == "Polska") & (ceny.rok == 2025)].iloc[0]
chk("4", "Cena pradu Polska 2025: panel vs Eurostat (srednia z polroczy)", cena_pradu, ceny_pl["cena_energii_eur_kwh"], tol=1e-6,
    uwaga=f"{len(pr)} notowan")
xl = pd.read_excel(RAW / "ceny_energii_i_paliw" / "ceny_paliw_biuletyn_olejowy.xlsx", sheet_name="Prices with taxes", header=None)
kol = {str(v): i for i, v in enumerate(xl.iloc[0].tolist()) if pd.notna(v)}
daty = pd.to_datetime(xl.iloc[3:, 0], errors="coerce")
cena_pb = pd.to_numeric(xl.iloc[3:, kol["PL_price_with_tax_euro95"]], errors="coerce")
cena_pb = cena_pb[daty.dt.year == 2025].mean() / 1000
chk("4", "Cena benzyny Polska 2025: panel vs Weekly Oil Bulletin (EUR/l)", cena_pb, ceny_pl["cena_benzyny_eur_litr"], tol=1e-6)
chk("4", "Zuzycie: 18 kWh/100 km i 7 l/100 km (relacja ceny)", 0.483, 18 * cena_pradu / (7 * cena_pb), tol=0.0005)

# rozdzial 2: BEV rejestracje 2025 vs PSNM
chk("2", "BEV w nowych rejestracjach 2025 (EAFO) vs PSNM 43,3 tys. (rozne zrodla)", 43.3, pl.loc[2025, "liczba_bev_w_nowych_rejestracjach"] / 1000, tol=1.0,
    uwaga="EAFO vs PSNM")
chk("2", "BEV we flocie 2025 (EAFO) vs PSNM 121 259 (rozne zrodla)", 121259, pl.loc[2025, "liczba_bev_we_flocie"], tol=3000, uwaga="EAFO vs PSNM")

# rozdzial 3: Krajowe ramy - moc 2025/2030 (zrodlo: 413 525 kW i 1 661 736 kW dla punktow ladowania)
chk("3", "Krajowe ramy: moc 2025 (tekst: 414 MW; zrodlo 413,525 MW)", 414, 413.525, tol=0.5)
chk("3", "Krajowe ramy: moc 2030 (tekst: 1 662 MW; zrodlo 1 661,736 MW)", 1662, 1661.736, tol=0.5)
afir25 = 219551 * 1.3 + 143932 * 0.8 + 9912 * 1.3 + 97 * 0.8
afir30 = 893150 * 1.3 + 590516 * 0.8 + 21505 * 1.3 + 340 * 0.8
chk("3", "Krajowe ramy: moc 2025 = formula AFIR (1,3 kW/BEV, 0,8 kW/PHEV; osobowe + lekkie uzytkowe) [kW]", 413525, afir25, tol=1)
chk("3", "Krajowe ramy: moc 2030 = formula AFIR [kW]", 1661736, afir30, tol=1)
chk("3", "Krajowe ramy: BEV+PHEV osobowe 2025 = 219 551 + 143 932", 363483, 219551 + 143932)
chk("3", "Krajowe ramy: BEV+PHEV osobowe 2030 = 893 150 + 590 516", 1483666, 893150 + 590516)
chk("3", "KPEiK: energia WEM 2040 = 863 ktoe * 11,63 GWh -> TWh ('10,04')", 10.04, 863 * 11.63 / 1000, tol=0.005)
chk("3", "KPEiK: energia WAM 2040 = 1127 ktoe ('13,11')", 13.11, 1127 * 11.63 / 1000, tol=0.005)
chk("3", "KPEiK: energia WEM 2025 = 64 ktoe ('0,74')", 0.74, 64 * 11.63 / 1000, tol=0.005)
chk("3", "KPEiK: energia WAM 2025 = 57 ktoe ('0,66')", 0.66, 57 * 11.63 / 1000, tol=0.005)
chk("3", "KPEiK: energia WEM 2030 = 228 ktoe ('2,65')", 2.65, 228 * 11.63 / 1000, tol=0.005)
chk("3", "KPEiK: energia WAM 2030 = 230 ktoe ('2,67')", 2.67, 230 * 11.63 / 1000, tol=0.005)
chk("3", "KPEiK: energia WEM 2035 = 505 ktoe ('5,87')", 5.87, 505 * 11.63 / 1000, tol=0.005)
chk("3", "KPEiK: energia WAM 2035 = 591 ktoe ('6,87')", 6.87, 591 * 11.63 / 1000, tol=0.005)
# porownanie modelu z KPEiK (informacyjnie)
chk("3,4", "Model (bazowy) 2040 vs KPEiK: flota EV 3,53 mln miesci sie miedzy WEM 3,01 a WAM 4,26", 1, int(3.013 <= NEV["bazowy"][2040] / 1e6 <= 4.257))

# ---------------------------------------------------------------- uzasadnienie scenariuszy (4.5.1)
def udzial_2040_dla_mnoznika(m):
    d = pd.DataFrame({"pkb": PKB25 + b_s["bazowy"] * (lata - 2025), "L": L25pl + m * prz, "panstwo": "Polska"})
    d["lnL"] = np.log1p(d["L"])
    return float(sigm(mS.predict(macierz(d, pS, ["pkb", "lnL"], mS.params.index))).iloc[-1] * 100)


chk("4", "Udzial EV 2040, mnoznik ladowarek 0,75 przy bazowym PKB", 35.6, udzial_2040_dla_mnoznika(0.75), tol=0.05)
chk("4", "Udzial EV 2040, mnoznik ladowarek 1,25 przy bazowym PKB", 40.6, udzial_2040_dla_mnoznika(1.25), tol=0.05)
for s, tys, proc in zip(okna, (50, 62, 74), (57, 71, 85)):
    punkty = sciezki[s].set_index("rok")["L"][2030] * pop25 / 1e5
    chk("4", f"Punkty ladowania 2030 {s} [tys.]", tys, punkty / 1000, tol=0.5)
    chk("4", f"Punkty ladowania 2030 {s} jako % celu 86 949", proc, 100 * punkty / 86949, tol=0.5)
chk("4", "Cel punktow 2025 (23 670) zrealizowany wg EAFO [%]", 61, 100 * 14521 / 23670, tol=0.5)

# ---------------------------------------------------------------- uzasadnienie zalozen zuzycia energii (4.7.1, 4.7.2)
es = pd.read_csv(RAW / "energia_transport" / "eurostat_nrg_bal_c_PL_FC_TRA_ROAD_E_E7000_KTOE.csv", encoding="utf-8-sig").set_index("rok")
GWH = 11.63                                  # 1 ktoe = 11,63 GWh
baza_gwh = es.loc[2000:2010, "ktoe"].mean() * GWH
chk("4", "Poziom bazowy zuzycia (trolejbusy) 2000-2010 ('ok. 21 GWh')", 21, baza_gwh, tol=0.5)
flota_sr = {r: (pl.loc[r, "liczba_ev_we_flocie"] + pl.loc[r - 1, "liczba_ev_we_flocie"]) / 2 for r in range(2022, 2026)}
netto = {r: es.loc[r, "ktoe"] * GWH - baza_gwh for r in range(2022, 2026)}
kwh_na_ev = {r: netto[r] * 1e6 / flota_sr[r] for r in range(2022, 2026)}
for r, t in zip(range(2022, 2026), (3165, 2809, 2978, 2486)):
    chk("4", f"Zuzycie na pojazd EV wg Eurostatu i EAFO {r} [kWh]", t, kwh_na_ev[r], tol=1)
chk("4", "Srednie zuzycie na pojazd EV 2022-2025 ('2 860 kWh')", 2860, np.mean(list(kwh_na_ev.values())), tol=5)
chk("4", "Zuzycie na pojazd EV wazone flota ('2 750 kWh')", 2750, sum(netto.values()) * 1e6 / sum(flota_sr.values()), tol=5)
chk("4", "Przyjete 2 970 kWh jest wieksze niz srednie z danych (gorne oszacowanie)", 1, int(2970 > np.mean(list(kwh_na_ev.values()))))
chk("4", "KPEiK 21 kWh/100 km x 15 000 km ('3 150 kWh')", 3150, 15000 / 100 * 21, tol=0.5)
chk("4", "KPEiK 23 kWh/100 km x 15 000 km ('3 450 kWh')", 3450, 15000 / 100 * 23, tol=0.5)
chk("4", "Eurostat 2025: zuzycie energii w transporcie drogowym ('0,49 TWh')", 0.49, es.loc[2025, "ktoe"] * GWH / 1000, tol=0.005)
chk("4", "Wzrost floty EV w 2025 ('okolo dwie trzecie')", 2 / 3, pl.loc[2025, "liczba_ev_we_flocie"] / pl.loc[2024, "liczba_ev_we_flocie"] - 1, tol=0.01)
chk("4", "Energia 2025 dla sredniej floty z roku ('0,56 TWh')", 0.56, flota_sr[2025] * e_pojazd / 1e9, tol=0.005)
chk("4", "Energia 2025 dla floty na koniec roku ('0,70 TWh')", 0.70, N25 * e_pojazd / 1e9, tol=0.005)

wyniki = pd.DataFrame(WYNIKI)
wyniki.to_csv(Path(sys.argv[1]) if len(sys.argv) > 1 else "wyniki_walidacji.csv", index=False, encoding="utf-8-sig")
print(wyniki["status"].value_counts().to_string())
print(wyniki[wyniki["status"] != "OK"].to_string(index=False, max_colwidth=90))

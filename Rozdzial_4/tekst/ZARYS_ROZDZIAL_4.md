# Rozdział 4 — zarys

**Opracowanie modelu prognostycznego liczby pojazdów EV w Polsce z uwzględnieniem uwarunkowań ekonomicznych i infrastruktury ładowania**

> Zarys oparty wyłącznie na wynikach z `Magisterka_Uporzadkowana\10_nowy_model` (nowy model). Wszystkie liczby pochodzą z plików CSV w `wyniki\wyniki_modelu` oraz z `METODOLOGIA_MODELU.md`. Miejsca na Twoje opisy oznaczono jako **[WKLEJ: ...]**.
> Rozbudowany szkic pisania: `SZKIC_ROZDZIALU_4.md` w tym samym folderze.

**Ścieżka obliczeń (oś rozdziału):**
dane panelowe → model udziału EV (logit + efekty stałe) → scenariusze PKB i ładowarek → udział EV w nowych rejestracjach → nowe EV → flota EV → energia [TWh/rok] → rozdział 5 (KSE)

---

## 4.1 Cel, zakres i charakter prognozy
- Cel: warunkowy model scenariuszowy — udział EV w nowych rejestracjach → liczba EV we flocie → roczne zapotrzebowanie na energię (2026–2040)
- EV = BEV + PHEV
- Panel krajów europejskich; Polska jako kraj prognozy
- Charakter: trendowa analiza wrażliwości — bez prawdopodobieństw i przedziałów predykcji, bez mechanicznego przełożenia celów UE na udział EV
- **Rys. 4.1** — schemat przepływu obliczeń (do narysowania)

## 4.2 Dane i zmienne modelu
Tu jest miejsce na opis źródeł. Dla każdej zmiennej: definicja, jednostka, źródło, okres, przetworzenie, ewentualne braki.

### 4.2.1 Zmienna objaśniana — udział EV w nowych rejestracjach
- (nowe BEV + nowe PHEV) / wszystkie nowe rejestracje osobowych, w %; w modelu logit
- Polska: 6,34% (2023), 5,70% (2024), 12,96% (2025)
- Źródło w repo: eksporty EAFO w `dane_surowe\samochody\<kraj>\` (4 tabele: flota całkowita, % floty, nowe rejestracje, % nowych rejestracji), zebrane do `tabela_samochody_panel.csv`
- **[WKLEJ: opis źródła EAFO, data pobrania (eksporty z 12.09.2026), definicja BEV/PHEV, ewentualne korekty i braki]**

### 4.2.2 Zmienna objaśniająca 1 — PKB per capita (PPS)
- Poziom liniowy, jednostka: PPS na mieszkańca; Polska 2025: 33 816,5
- Źródło w repo: Eurostat `nama_10_pc_linear.csv` (current prices, PPS, EU27 od 2020, per capita) → `tabela_pkb_panel.csv`
- Rola: zamożność, zdolność zakupu droższego pojazdu
- Uwaga: dane za 2025 r. są wstępne (flaga „p” Eurostatu, m.in. dla Polski), a 2025 jest kotwicą wszystkich ścieżek PKB w scenariuszach
- **[WKLEJ: opis pobrania z Eurostatu, kod zbioru, uzupełnienia/szacunki dla ostatnich lat]**

### 4.2.3 Zmienna objaśniająca 2 — publiczne punkty ładowania
- Punkty ładowania (AC+DC) na 100 tys. mieszkańców, w modelu ln(1+L); Polska 2025: 39,79
- Źródło w repo: eksporty EAFO w `dane_surowe\ladowarki\<kraj>\` + Eurostat `tps00001_linear.csv` (ludność) → `tabela_ladowarki_panel.csv`, `tabela_ludnosc_panel.csv`
- Dlaczego logarytm: malejące efekty krańcowe, obsługa wartości zerowych
- Ograniczenie: tylko infrastruktura publiczna (bez wallboxów domowych i firmowych)
- **[WKLEJ: opis pobrania danych o ładowarkach, definicja punktu ładowania, sposób przeliczenia na 100 tys. mieszkańców]**

### 4.2.4 Zmienna testowana porównawczo — relacja kosztu EV do benzyny
- Definicja (skrypt `przygotuj_tabele_cen_energii_i_paliw.py`): koszt 100 km na prąd (cena prądu × 18 kWh) / koszt 100 km na benzynie (cena benzyny × 7 l)
- To relacja kosztów **eksploatacji**, nie pełne TCO (bez ceny zakupu, serwisu, ubezpieczenia)
- Źródła w repo: Eurostat `nrg_pc_204_linear.csv` (energia elektryczna dla gospodarstw domowych, pasmo 2 500–4 999 kWh, z podatkami, średnia z półrocznych cen) oraz biuletyn olejowy UE `ceny_paliw_biuletyn_olejowy.xlsx` (benzyna Euro 95, ceny z podatkami, średnia roczna)
- Wynik: nieistotna (p = 0,527 w modelu rozszerzonym; p = 0,3507 na wspólnej próbie) → nie weszła do modelu scenariuszowego
- Polska 2025: 0,483 (prąd na 100 km kosztuje ok. 48% kosztu benzyny); zakres w próbie 0,109–0,642
- Norwegii nie ma w próbach z relacją kosztu (brak ceny paliw), więc jest tylko w wariancie scenariuszowym
- **[WKLEJ: opis źródeł cen, uśrednianie roczne, przyjęte zużycia 18 kWh i 7 l]**

### 4.2.5 Dane do przeliczenia na flotę
- Flota samochodów osobowych: GUS (BDL, zmienna 32561; plik `BDL_32561_...csv`, pobrano 30.12.2026), stan 2024 po korekcie CEPiK: 22 951 213; stan 2025: 24 356 010 (dane, baza prognozy floty całkowitej)
- Baza EV 2025: 235 300 pojazdów
- **[WKLEJ: opis danych GUS i uzasadnienie korekty CEPiK]**

### 4.2.6 Przygotowanie danych i liczebność prób
- Czyszczenie: nazwy państw, jednostki, sortowanie, kontrola zakresów, usuwanie niekompletnych obserwacji
- **Tab. 4.1** — źródła danych i zmienne (zmienna | źródło | okres | jednostka | rola)
- **Tab. 4.2** — liczebność prób:

| Model | Obserwacje | Państwa | Okres |
|---|---:|---:|---|
| Podstawowy (PKB + relacja kosztu) | 431 | 28 | 2009–2025 |
| Rozszerzony (+ ładowarki) | 154 | 27 | 2020–2025 |
| **Scenariuszowy (PKB + ładowarki)** | **171** | **30** | **2020–2025** |

- Opcjonalnie: statystyki opisowe i korelacje (METODOLOGIA, Etap 2; próba n = 154)

## 4.3 Specyfikacja modelu
- Logit zmiennej objaśnianej: logit(p) = ln(p/(1−p)), odwrotnie sigmoid; ogranicza prognozę do (0%, 100%), sam z siebie nie gwarantuje kształtu S
- Efekty stałe państw (zmienne zero-jedynkowe) — kontrola trwałych różnic między krajami
- Estymacja: OLS, błędy odporne klastrowane po państwie
- Trzy warianty:
  1. podstawowy: PKB + relacja kosztu
  2. rozszerzony: PKB + relacja kosztu + ln(1+L)
  3. **scenariuszowy: PKB + ln(1+L)**
- Interpretacja: zależności warunkowe w panelu, nie efekty przyczynowe

## 4.4 Wyniki estymacji, wybór modelu i walidacja
**Tab. 4.3 — wybrany model scenariuszowy** (171 obs., 30 państw, R² = 0,9399 w próbie)

| Zmienna | Współczynnik | Błąd std. | p-value |
|---|---:|---:|---:|
| Stała | −5,6553 | 0,4409 | 1,16e-37 |
| PKB per capita PPS | 0,00003779 | 0,00000836 | 6,12e-06 |
| ln(1 + ładowarki / 100 tys. mieszk.) | **0,5062** | 0,0703 | 5,83e-13 |

**Interpretacja współczynnika ładowarek** (skala logitowa, nie punkty procentowe):
- podwojenie ładowarek ≈ +0,35 w logitach (0,5062 · ln 2), czyli szanse (odds) rosną ok. 1,4 razy
- +1 000 PPS PKB ≈ +0,038 w logitach, czyli szanse rosną ok. 1,04 razy
- infrastruktura i adopcja rosną razem, więc nie wnioskujemy o przyczynowości

**Tab. 4.4 — modele porównawcze** (podstawowy: R² = 0,5694; rozszerzony: R² = 0,9536, koszt p = 0,527 — pełne tabele w `Rozdzial_4_draft.md`, sekcje 4.2.1–4.2.2)

**Walidacja historyczna** (trening 2020–2023, test 2024–2025, **Tab. 4.5**):

| Próba i model | R² test | MAE (p.p.) | RMSE (p.p.) | Obs. test |
|---|---:|---:|---:|---:|
| Wspólna próba, z kosztem | 0,8053 | 5,44 | 7,88 | 53 |
| Wspólna próba, bez kosztu | 0,8196 | 5,26 | 7,58 | 53 |
| Pełna próba, bez kosztu | 0,7818 | 6,66 | 10,25 | 58 |

- Uzasadnienie wyboru: bez kosztu nieco lepsze metryki + koszt nieistotny (p = 0,3507) — decyzja specyfikacyjna, nie dowód braku znaczenia kosztów
- Odporność wybranego modelu (`test_odpornosc_modelu_scenariuszowego.csv`, **Tab. 4.11**): wyłączanie Norwegii, Holandii, Danii, Szwecji, Finlandii i Luksemburga; współczynnik przy ln(1+L) pozostaje dodatni (0,47–0,51), prognoza 2040 zmienia się o najwyżej 0,7 p.p., a po wyłączeniu Norwegii rośnie o 1,2–3,3 p.p. (np. bazowy 38,4% → 40,5%)
- Uwaga: starszy `test_odpornosc_modelu_ev.csv` dotyczy modelu z kosztem, bez Norwegii w próbie (wiersz „bez_Norwegia” = pełna próba), więc nie nadaje się do tezy o odporności na usunięcie lidera
- Test kroczący dla Polski (3 prognozy jednoroczne; próba wspólna, model bez kosztu; `test_kroczacy_polska.csv`): MAE 2,22 p.p. bez korekty, 3,06 p.p. z korektą — charakter diagnostyczny
- Anomalia 2024 w Polsce: spadek z 6,34% do 5,70%, potem 12,96% w 2025 — model nie koryguje reszt

## 4.5 Scenariusze trendowe
**Tab. 4.6 — parametry scenariuszy** (wspólna kotwica PKB 2025 = 33 816,5 PPS; ładowarki 2025 = 39,79 / 100 tys.)

| Scenariusz | Okno trendu PKB | Nachylenie PKB (PPS/rok) | Mnożnik przyrostu ładowarek |
|---|---|---:|---:|
| Ostrożny | 2008–2025 | 1 075,00 | 0,75 |
| Bazowy | 2015–2025 | 1 460,78 | 1,00 |
| Przyspieszony | 2020–2025 | 1 904,91 | 1,25 |

- PKB: PKB(t) = PKB(2025) + b·(t − 2025)
- Ładowarki: krzywa logistyczna dopasowana do Polski 2020–2025 (K ≈ 238,9; r ≈ 0,499; t₀ ≈ 2028,2), mnożnik dotyczy przyrostu ponad poziom 2025
- Brak osobnego impulsu regulacyjnego UE (cele dotyczą średnich emisji CO₂ flot producentów, nie udziału BEV+PHEV)
- Ścieżki wejściowe 2040 (ostrożny / bazowy / przyspieszony): PKB 49 942 / 55 728 / 62 390 PPS; ładowarki 189 / 238 / 288 na 100 tys.

**Tab. 4.7 — prognozowany udział EV w nowych rejestracjach:**

| Rok | Ostrożny | Bazowy | Przyspieszony |
|---|---:|---:|---:|
| 2025 (obserwacja) | 12,96% | 12,96% | 12,96% |
| 2026 | 11,9% | 12,5% | 13,1% |
| 2030 | 20,1% | 23,2% | 26,4% |
| 2035 | 26,3% | 31,7% | 37,7% |
| 2040 | 30,8% | 38,4% | 46,8% |

- Rys. 4.2 `scenariusze_wejsciowe_ev_2020_2040.png`; Rys. 4.3 `sciezki_wejsciowe_scenariuszy_ev_2020_2040.png`
- Pierwszy rok prognozy (2026) może być poniżej obserwacji 2025 — wynik równania bez korekty reszty
- Punkt odniesienia: PSNM „Polish EV Outlook 2025” (rząd wielkości, nie walidacja — inny zakres pojazdów)

## 4.6 Przeliczenie udziału EV na liczbę pojazdów
- Prognoza floty całkowitej: F(t) = F(t−1) + R(t), start: flota GUS 2025 (24,36 mln); **Tab. 4.8**: 2025 (GUS): 24,36 mln; 2030: 27,51 mln; 2035: 31,35 mln; 2040: 35,87 mln (Rys. 4.4 `prognoza_calkowitej_flota_samochodow_2025_2040.png`)
- Nowe EV: N_new(t) = R(t) · p(t)/100; flota EV: N(t) = N(t−1) + N_new(t), start 235 300 (2025)

**Tab. 4.9 — flota EV:**

| Scenariusz | 2030 | 2035 | 2040 |
|---|---:|---:|---:|
| Ostrożny | 0,748 mln | 1,679 mln | 2,996 mln |
| Bazowy | 0,808 mln | 1,913 mln | 3,535 mln |
| Przyspieszony | 0,870 mln | 2,164 mln | 4,125 mln |

- Ograniczenie: brak wycofań pojazdów (flota całkowita i EV) — wyniki mogą być zawyżone
- Ograniczenie: liniowy trend rejestracji 2020–2024 → 547 tys. (2025) → 961 tys. (2040); flota całkowita 35,9 mln to ok. 983 aut na 1000 mieszkańców (2025: 667, 2024: 629, przy ludności z 2025 r.), więc to **górne oszacowanie**
- **Tab. 4.12 — wrażliwość floty EV 2040 na założenie o rejestracjach** (`wrazliwosc_floty_ev_na_rejestracje.csv`):

| Scenariusz | Trend liniowy (model) | Stałe rejestracje 2025 (547 tys.) | Stałe wg EAFO 2025 (598 tys.) |
|---|---:|---:|---:|
| Ostrożny | 3,00 mln / 8,9 TWh | 2,13 mln / 6,3 TWh | 2,31 mln / 6,8 TWh |
| Bazowy | 3,53 mln / 10,5 TWh | 2,49 mln / 7,4 TWh | 2,70 mln / 8,0 TWh |
| Przyspieszony | 4,13 mln / 12,3 TWh | 2,88 mln / 8,5 TWh | 3,12 mln / 9,3 TWh |

## 4.7 Zapotrzebowanie na energię elektryczną
- Założenia (`zalozenia_zuzycia_energii_ev.csv`): 15 000 km/rok, 18 kWh/100 km, **straty ładowania 10%** → **2 970 kWh/rok na EV**
- E(t) = N_EV(t) · 2 970 / 10⁹ [TWh/rok] (to roczne zapotrzebowanie, nie suma skumulowana)
- **[WKLEJ: uzasadnienie przyjętych wartości — źródła, różnice BEV vs PHEV, wpływ sezonu]**

**Tab. 4.10 — energia (TWh/rok):**

| Scenariusz | 2030 | 2035 | 2040 |
|---|---:|---:|---:|
| Ostrożny | 2,22 | 4,99 | 8,90 |
| Bazowy | 2,40 | 5,68 | 10,50 |
| Przyspieszony | 2,58 | 6,43 | 12,25 |

- Rys. 4.5 `prognoza_scenariusze_wejsciowe_flota_energia_ev_2024_2040.png`
- Ograniczenie: to samo zużycie dla BEV i PHEV (PHEV mogą zużywać mniej energii z sieci)
- Odniesienie do krajowego zużycia energii: **[WKLEJ: roczne zużycie energii elektrycznej w Polsce z wiarygodnego źródła, np. ARE lub PSE — nie wpisywać wartości z pamięci]**

## 4.8 Podsumowanie i ograniczenia
- Wyniki 2040: udział EV 30,8–46,8%, flota 3,00–4,13 mln, energia 8,9–12,3 TWh/rok
- Ograniczenia: krótki szereg ładowarek (2020–2025); walidacja na 2 latach; brak wycofań i liniowy trend rejestracji (górne oszacowanie floty i energii, patrz Tab. 4.12); BEV i PHEV razem; brak jawnego modelu regulacji UE; brak przedziałów predykcji; brak interpretacji przyczynowej; tylko ładowarki publiczne; PKB 2025 wstępny
- Przejście do rozdziału 5: wynik w TWh/rok jest wejściem do oceny wpływu na wytwarzanie, przesył i dystrybucję w KSE (moc szczytowa wymaga osobnej analizy profilu ładowania — w tym rozdziale jej nie szacujemy)

---

## Lista rysunków i tabel
- Rys. 4.1 schemat obliczeń (do narysowania); Rys. 4.2–4.5 gotowe (patrz wyżej); opcjonalnie `dane_przetworzone\wykresy\trend_relacji_kosztu_2008_2040.png` (wariant z kosztem)
- Tab. 4.1–4.12 jak wyżej (4.11 odporność modelu scenariuszowego, 4.12 wrażliwość na rejestracje)

## Uwagi do spójności z resztą pracy
1. W `praca.md` rozdz. 4 zawiera jeszcze **stary model** (4 zmienne, dotacje, R² within 0,8967, 25 obserwacji) — po wklejeniu nowego tekstu trzeba go zastąpić, w tym tabelę wyników
2. Stary opis zmiennej cen energii/paliwa jako „TCO” zamień na „relację kosztów eksploatacji”
3. Bibliografia [9]–[12] to EAFO — dopisz Eurostat, GUS, Weekly Oil Bulletin, rozporządzenia 2023/851 i 2025/1214 oraz PSNM
4. Przed złożeniem zweryfikuj status regulacji UE po przeglądzie 2026

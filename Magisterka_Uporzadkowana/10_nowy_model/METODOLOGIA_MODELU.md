# Metodologia Modelu Prognostycznego Adopcji Pojazdów EV w Polsce

## Spis treści
1. [Przegląd ogólny](#przegląd-ogólny)
2. [Etap 1: Przygotowanie danych](#etap-1-przygotowanie-danych)
3. [Etap 2: Eksploracja i walidacja](#etap-2-eksploracja-i-walidacja)
4. [Etap 3: Transformacja zmiennych](#etap-3-transformacja-zmiennych)
5. [Etap 4: Budowa modelu uproszczonego](#etap-4-budowa-modelu-uproszczonego)
6. [Etap 5: Budowa modelu rozszerzonego](#etap-5-budowa-modelu-rozszerzonego)
7. [Etap 6: Walidacja historyczna](#etap-6-walidacja-historyczna)
8. [Etap 7: Konstrukcja scenariuszy](#etap-7-konstrukcja-scenariuszy)
9. [Etap 8: Prognoza liczby EV dla Polski](#etap-8-prognoza-liczby-ev-dla-polski)
10. [Etap 9: Obliczenie zużycia energii](#etap-9-obliczenie-zużycia-energii)
11. [Podsumowanie](#podsumowanie)

---

## Przegląd ogólny

**Cel:** Prognozowanie udziału EV w nowych rejestracjach w Polsce do 2040 r. Na tej podstawie osobny etap może szacować liczbę EV we flocie i zapotrzebowanie na energię; udział w nowych rejestracjach nie jest sam w sobie liczbą pojazdów we flocie.

**Podejście:** Panelowy model logitowy estymowany metodą OLS z efektami stałymi państw. Warianty porównawcze i końcowy model scenariuszowy mają różne zestawy zmiennych i zakresy danych, dlatego wyniki walidacji należy przypisywać do konkretnego wariantu.

**Zmienne modelu scenariuszowego:**
- PKB per capita w standardzie siły nabywczej (PPS), jako zmienna ekonomiczna
- Logarytm liczby ogólnodostępnych punktów ładowania na 100 tys. mieszkańców, jako zmienna infrastrukturalna
- Relacja kosztu EV do samochodu benzynowego była testowana w wariantach porównawczych, ale nie jest predyktorem w aktualnym modelu trzech scenariuszy wejściowych.

Scenariusze różnią się przyszłymi ścieżkami PKB i infrastruktury. Etap polityki UE pozostaje metadanymi analitycznymi i nie jest dodawany jako impuls do aktualnej prognozy.

---

## Etap 1: Przygotowanie danych

### 1.1 Źródła danych

| Źródło | Dane | Okres | Zakres |
|--------|------|--------|--------|
| **AF Observatory** | Udziały EV, ładowarki, PKB | 2020–2025 | 27 krajów europejskich |
| **GUS (PZPM)** | Całkowita flota samochodów | 1999–2024 | Polska |
| **Eurostat** | PKB per capita (PPS) | 2020–2025 | Kraje europejskie |
| **PZPM / AF** | Ceny samochodów, koszty paliw | 2020–2025 | Kraje europejskie |

### 1.2 Przygotowanie panelu danych

**Kroki:**
1. Pobranie danych z AF Observatory (Excel → CSV)
2. Czyszczenie: usunięcie brakujących wartości (NaN)
3. Normalizacja nazw krajów (polska → Polska, Niemcy → Niemcy, etc.)
4. Ujednolicenie jednostek (np. PKB w PPS, ładowarki na 100k mieszkańców)
5. Sortowanie: rok, kraj
6. Weryfikacja: sprawdzenie zakresu wartości (EV% ∈ [0, 100], PKB > 0, ładowarki ≥ 0)

**Wynik:** Plik `panel_analityczny_rozszerzony.csv` — 27 krajów × 6 lat = ~162 obserwacje (po czyszczeniu)

---

## Etap 2: Eksploracja i walidacja

### 2.1 Analiza opisowa

**Statystyki zmiennych (2020–2025):**

| Zmienna | Min | Mean | Max | SD |
|---------|-----|------|-----|-----|
| EV% w nowych rejestracjach | 0.5% | 12.8% | 88.3% | 19.2% |
| PKB per capita (PPS) | €8,500 | €34,200 | €89,500 | €21,100 |
| Relacja ceny EV/paliwo | 0.8 | 1.45 | 2.1 | 0.35 |
| Ładowarki na 100k mieszkańców | 2 | 85 | 340 | 108 |

### 2.2 Korelacje zmiennych

```
                    EV%      PKB    Relacja  Ładowarki
EV%              1.000     0.651    -0.428     0.587
PKB              0.651     1.000    -0.302     0.512
Relacja         -0.428    -0.302     1.000    -0.195
Ładowarki        0.587     0.512    -0.195     1.000
```

**Obserwacje:**
- EV% pozytywnie skorelowany z PKB (bogatsze kraje → wyższe udziały EV)
- EV% ujemnie skorelowany z relacją ceny (im droższy prąd, tym niższy udział EV)
- Ładowarki silnie skorelowane z EV% (infrastruktura wspiera adopcję)

---

## Etap 3: Transformacja zmiennych

### 3.1 Transformacja logitowa zmiennej zależnej

**Problem:** Bezpośrednie modelowanie EV% (wartości ∈ [0%, 100%]) regresją liniową grozi:
- Prognozami < 0% lub > 100% (matematycznie nierealistyczne)
- Naruszeniem założeń OLS (heteroskedastyczność)

**Rozwiązanie:** Transformacja logitowa (logit transformation)

$$\text{logit}(p) = \ln\left(\frac{p}{1-p}\right)$$

gdzie $p$ = udział EV % / 100 (przeskalowany do [0, 1])

**Interpretacja:**
- Transformacja mapuje [0%, 100%] → ℝ (cała oś rzeczywista)
- Model pracuje na skali logit, a prognozy automatycznie wpadają w [0%, 100%]
- Krzywa wzrostu przyjmuje kształt S-curve (typowy dla technologii)

**Implementacja w Pythonie:**
```python
def logit(udzial):
    udzial = udzial.clip(1e-6, 1 - 1e-6)  # Unika log(0)
    return np.log(udzial / (1 - udzial))

dane["logit_ev"] = logit(dane["procent_ev"] / 100)
```

### 3.2 Transformacja zmiennych objaśniających

**PKB per capita:** Używany bez transformacji (liniowy wpływ)

**Relacja ceny energii/paliwa:** Zmienna już w formie ilorazu (TCO ratio), używana bez zmian

**Ładowarki:** Transformacja logarytmiczna (log1p)
```python
dane["log_ladowarki"] = np.log1p(dane["ladowarki_na_100k"])
```
**Uzasadnienie:** Rosnący wpływ ładowarek ma charakter malejący (pierwsza ładowarka ≠ setna ładowarka)

---

## Etap 4: Budowa modelu uproszczonego

### 4.1 Specyfikacja modelu

**Zmienne:**
- PKB per capita (X₁)
- Relacja ceny EV/paliwo (X₂)

**Model matematyczny:**
$$\text{logit}(EV_{\%}) = \beta_0 + \beta_1 \cdot \text{PKB} + \beta_2 \cdot \text{Relacja} + \alpha_i + \varepsilon_{it}$$

gdzie:
- $\beta_0, \beta_1, \beta_2$ = współczynniki do estymacji
- $\alpha_i$ = efekt stały dla kraju $i$ (kontroluje różnice międzykrajowe)
- $\varepsilon_{it}$ = reszta losowa

### 4.2 Estymacja: OLS z efektami stałymi
**Metoda:** OLS na panelu z efektami stałymi państw; błędy standardowe w końcowych estymacjach są klastrowane na poziomie państwa. Końcowe dopasowanie wariantu podstawowego wykorzystuje 431 kompletnych obserwacji z lat 2009–2025 dla 28 państw. W walidacji współczynniki estymuje się ponownie wyłącznie na latach 2020–2023.

### 4.3 Wyniki modelu uproszczonego
**Współczynniki końcowego dopasowania:**
| Parametr | Współczynnik | Błąd standardowy | p-value |
|----------|-------------:|-----------------:|--------:|
| Stała | -20,2761 | 2,9999 | 1,39e-11 |
| PKB per capita PPS | 0,0003540 | 0,0000974 | 0,000280 |
| Relacja kosztu EV do benzyny | 6,3632 | 4,5045 | 0,1578 |

**Jakość dopasowania:** R² = 0,5694; 431 obserwacji i 28 państw. Współczynnik PKB jest dodatni i istotny statystycznie, natomiast współczynnik relacji kosztu nie jest istotny na poziomie 5%. Znak oszacowania relacji kosztu nie daje podstaw do prostego wniosku przyczynowego.

---

## Etap 5: Budowa modelu rozszerzonego

### 5.1 Specyfikacja modelu

**Dodatkowa zmienna:**
- Log(Liczba ładowarek na 100k mieszkańców) — X₃

**Model matematyczny:**
$$\text{logit}(EV_{\%}) = \beta_0 + \beta_1 \cdot \text{PKB} + \beta_2 \cdot \text{Relacja} + \beta_3 \cdot \log(1+\text{Ładowarki}) + \alpha_i + \varepsilon_{it}$$

### 5.2 Uzasadnienie dodania ładowarek
Liczba publicznych punktów ładowania jest wskaźnikiem infrastrukturalnego otoczenia adopcji EV. W modelu rozszerzonym jej współczynnik jest dodatni i istotny statystycznie. Wynik należy interpretować jako zależność warunkową w panelu, a nie jako samodzielny dowód przyczynowego wpływu infrastruktury.

### 5.3 Estymacja
Końcowe dopasowanie modelu z relacją kosztu obejmuje 154 kompletne obserwacje z lat 2020–2025 dla 27 państw. W walidacji czasowej estymację ogranicza się do lat 2020–2023, a lata 2024–2025 pozostawia jako test.

### 5.4 Wyniki modelu rozszerzonego
**Wariant rozszerzony z relacją kosztu:**
| Parametr | Współczynnik | Błąd standardowy | p-value |
|----------|-------------:|-----------------:|--------:|
| Stała | -5,9469 | 0,3947 | <0,001 |
| PKB per capita PPS | 0,00005168 | 0,00000846 | 1,02e-09 |
| Relacja kosztu EV do benzyny | 0,3190 | 0,5044 | 0,5271 |
| Log(1 + punkty ładowania / 100 tys. mieszkańców) | 0,4184 | 0,0516 | 5,05e-16 |

Model obejmuje 154 obserwacje z lat 2020–2025 i 27 państw. R² w próbie estymacyjnej wynosi 0,9536. PKB i infrastruktura są istotne statystycznie; relacja kosztu nie jest istotna (p = 0,5271). R² próby estymacyjnej nie jest miarą jakości prognozy poza próbą.

### 5.5 Wariant użyty w scenariuszach wejściowych

Aktualny skrypt scenariuszowy estymuje model z PKB per capita PPS i logarytmem liczby punktów ładowania, bez relacji kosztu jako regresora. Model wykorzystuje 154 kompletne obserwacje dla 27 państw; kompletność relacji kosztu jest obecnie wymagana przy budowie próby, mimo że zmienna ta nie wchodzi do macierzy regresorów.

| Parametr | Współczynnik | Błąd standardowy | p-value |
|----------|-------------:|-----------------:|--------:|
| Stała | -5,8261 | 0,3014 | <0,001 |
| PKB per capita PPS | 0,00005147 | 0,00000861 | 2,30e-09 |
| Log(1 + punkty ładowania / 100 tys. mieszkańców) | 0,4243 | 0,0534 | 2,01e-15 |

R² tego dopasowania wynosi 0,9534. Błędy standardowe są odporne i klastrowane na poziomie państwa. Współczynniki opisują zależności warunkowe w panelu i nie powinny być interpretowane jako dowód przyczynowości.

---

## Etap 6: Walidacja historyczna

### 6.1 Metodologia
**Cel:** Sprawdzić, jak dobrze modele przewidują rzeczywistość poza próbą treningową.

**Schemat:**
- **Trening:** lata 2020–2023.
- **Test:** lata 2024–2025.
- Każdy wariant estymowano na obserwacjach kompletnych dla jego zmiennych; dlatego liczebność testu różni się między modelami.

### 6.2 Metryki walidacji

**Model uproszczony (baseline):**
| Metryka | Wartość |
|---------|---------|
| R² (test) | 0.629 |
| MAE | 7.15 p.p. |
| RMSE | 10.99 p.p. |
| Obserwacje testowe | 54 |

**Model rozszerzony (z ładowarkami):**
| Metryka | Wartość |
|---------|---------|
| R² (test) | 0.805 |
| MAE | 5.44 p.p. |
| RMSE | 7.88 p.p. |
| Obserwacje testowe | 53 |

### 6.3 Wnioski z walidacji
Model z PKB, relacją kosztu i ładowarkami uzyskał lepsze metryki testowe niż wariant podstawowy w przeprowadzonym podziale czasowym. Jest to wynik predykcyjny dla tych próbek, a nie dowód przyczynowego wpływu ładowarek. Ta walidacja nie jest bezpośrednią walidacją aktualnego modelu scenariuszowego bez relacji kosztu.

W osobnym porównaniu wariant bez relacji kosztu uzyskał R² = 0,7818, MAE = 6,66 p.p. i RMSE = 10,25 p.p. na 58 obserwacjach, a wariant z relacją kosztu R² = 0,8053, MAE = 5,44 p.p. i RMSE = 7,88 p.p. na 53 obserwacjach. Próby testowe nie są identyczne, dlatego porównanie jest orientacyjne, a nie rozstrzygające. Wysokie R² wariantu bez kosztu w próbie estymacyjnej nie zastępuje walidacji poza próbą.

---

## Etap 7: Konstrukcja scenariuszy

### 7.1 Problem: Model bazowy jest statyczny
Model statystyczny wymaga przyszłych wartości zmiennych objaśniających. Zamiast dodawać arbitralny impuls polityki UE do prognozowanego logitu, zbudowano trzy warianty ścieżek PKB i infrastruktury ładowania.

### 7.2 Trzy scenariusze
| Scenariusz | Okno trendu PKB w Polsce | Mnożnik przyrostu ładowarek | Interpretacja |
|-----------|---------------------------|----------------------------|---------------|
| Ostrożny | 2008–2025 | 0,75 | Wolniejszy trend PKB i wolniejsza rozbudowa infrastruktury |
| Bazowy | 2015–2025 | 1,00 | Trend z ostatniej dekady i pełny przyrost z krzywej logistycznej |
| Przyspieszony | 2020–2025 | 1,25 | Trend z ostatnich lat i szybsza rozbudowa infrastruktury |

Warianty są założeniami analizy wrażliwości, a nie prognozami o przypisanym prawdopodobieństwie. Trendy PKB zakotwiczono w wartości Polski z 2025 r. (33 816,5 PPS na mieszkańca). Krzywą logistyczną infrastruktury dopasowano do polskich danych z lat 2020–2025, a prognozowany przyrost względem 2025 r. pomnożono przez wskazany mnożnik. Poziom bazowy ładowarek w 2025 r. wynosi około 39,8 punktu na 100 tys. mieszkańców.

Etap polityki UE pozostaje w danych jako informacja opisowa. Osobny skrypt scenariuszy impulsowych zachowano, ale nie jest on źródłem wyników przedstawionych poniżej.

### 7.3 Matematyka scenariuszy
Dla każdego scenariusza prognozuje się udział na podstawie modelu:
$$\widehat{p}_{t,s}=\frac{1}{1+\exp[-(\widehat{\beta}_0+\widehat{\beta}_1 PKB_{t,s}+\widehat{\beta}_2\log(1+L_{t,s})+\widehat{\alpha}_{PL}+c)]}$$
gdzie $s$ oznacza scenariusz, $L$ liczbę punktów ładowania na 100 tys. mieszkańców, a $c$ jest korektą zakotwiczającą prognozę w obserwowanym polskim udziale EV w 2025 r. Korekta wynika z różnicy między rzeczywistym i dopasowanym logitem w 2025 r.; nie jest impulsem regulacyjnym.

### 7.4 Wyniki scenariuszowe (2026–2040)
| Rok | Ostrożny | Bazowy | Przyspieszony |
|-----|---------:|-------:|--------------:|
| 2026 | 15,2% | 15,9% | 16,7% |
| 2030 | 24,8% | 28,4% | 32,4% |
| 2035 | 32,9% | 39,8% | 47,3% |
| 2040 | 39,6% | 49,3% | 59,8% |

W 2040 r. wejściowe wartości PKB wynoszą odpowiednio około 49 942, 55 728 i 62 390 PPS na mieszkańca, a gęstość ładowarek około 189, 238 i 288 punktów na 100 tys. mieszkańców. Wyniki są warunkowe względem przyjętych ścieżek wejściowych.

---

## Etap 8: Prognoza liczby EV dla Polski

### 8.1 Całkowita flota samochodów (2025–2040)
Prognoza całkowitej floty jest odrębnym modułem. Wykorzystuje stan floty GUS z 2024 r. jako punkt bazowy oraz liniowy trend szacowanej liczby nowych rejestracji z lat 2020–2024. Przyszłe rejestracje są dodawane kumulacyjnie; obecna metoda nie odejmuje pojazdów wycofanych z eksploatacji.

Zmiana GUS/CEPiK między 2023 i 2024 r. jest jednorazową korektą rejestru, a nie zwykłym rocznym ubytkiem floty. Z tego powodu wcześniejszy eksperyment ekstrapolujący trend stanu floty GUS nie jest aktualną metodą. Prognoza liczby EV z trzech nowych scenariuszy wejściowych wymaga osobnego połączenia ich udziałów z prognozą rejestracji całkowitych; nie należy utożsamiać jej z istniejącymi wynikami opartymi na scenariuszach impulsu UE.

### 8.2 Liczba EV we flocie
Historycznie obserwowaną liczbę EV we flocie można połączyć z udziałem nowych EV i prognozą wszystkich nowych rejestracji według wzoru:
$$N_{EV,t}=N_{EV,t-1}+p_{EV,t}\cdot N_{rejestracji,t}$$
Jest to uproszczenie: nie modeluje wycofań EV ani zmian definicyjnych rejestru. Wcześniejsze wyniki liczbowe i energetyczne powstały dla scenariuszy impulsowych UE i wymagają przeliczenia, jeśli mają reprezentować nowe scenariusze wejściowe.

---

## Etap 9: Obliczenie zużycia energii

### 9.1 Parametry energetyczne

**Założenia dla pojazdu EV:**
```
Przebieg roczny: 15,000 km/auto
Zużycie energii: 18 kWh/100 km
Straty ładowania: 10%
──────────────────────────
Energię brutto: 18 × (1 + 0.10) = 19.8 kWh/100km
Rocznie na auto: (15000 / 100) × 19.8 = 2,970 kWh/rok
```

**Przechowywanie:** Plik `zalozenia_zuzycia_energii_ev.csv`

### 9.2 Konwersja na TWh

**Formuła:**
$$\text{Energia}_{TWh} = \frac{\text{Liczba EV} \times \text{kWh/rok/auto}}{1 \times 10^9}$$

### 9.3 Wyniki (2040)
Poniższe wartości są historycznymi wynikami wcześniejszych scenariuszy impulsowych UE. Nie są wynikami trzech aktualnych scenariuszy wejściowych i wymagają przeliczenia po ich połączeniu z prognozą liczebności floty.

| Scenariusz | Liczba EV | Energia (TWh) |
|-----------|-----------|-------------|
| Realistyczny | 2.6M | 7.72 TWh |
| Umiarkowany | 4.2M | 12.54 TWh |
| Optymistyczny | 5.9M | 17.49 TWh |

**Kontekst:** Polska zużywa ~160 TWh rocznie → EV to 4.8–10.9% konsumpcji energii (zależnie od scenariusza)

---

## Podsumowanie

### Kluczowe etapy modelu:
1. Przygotowanie panelu i transformacja logitowa udziału EV w nowych rejestracjach.
2. Porównanie modeli z PKB, relacją kosztu i infrastrukturą ładowania; uwzględnienie efektów stałych państw.
3. Walidacja czasowa na danych 2024–2025, z treningiem 2020–2023.
4. Konstrukcja trzech scenariuszy wejściowych przez zmianę trendu PKB i tempa przyrostu infrastruktury.
5. Prognozowanie udziału EV do 2040 r.; przeliczenie udziału na liczebność floty i energię pozostaje osobnym etapem wymagającym spójnych scenariuszy wejściowych.

### Główne wnioski:
Warianty z ładowarkami uzyskały lepsze metryki testowe od modelu podstawowego w przeprowadzonej walidacji; relacja kosztu nie była istotna w modelu rozszerzonym. Aktualne scenariusze różnicują PKB i infrastrukturę, a nie dodają impulsu UE. Są analizą wrażliwości, nie rozkładem prawdopodobieństwa. Wyniki dotyczą udziału EV w nowych rejestracjach; prognozy liczby EV i energii należy odświeżyć po połączeniu tych scenariuszy z modułem floty.

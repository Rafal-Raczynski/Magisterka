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
11. [Odtwarzalność](#odtwarzalność)
12. [Podsumowanie](#podsumowanie)

---

## Przegląd ogólny
**Cel i wynik:** Model prognozuje udział pojazdów elektrycznych w nowych rejestracjach samochodów osobowych w Polsce do 2040 r. W tym projekcie „EV” oznacza łącznie BEV i PHEV. Prognozowany udział jest następnie łączony z prognozą liczby wszystkich nowych rejestracji, aby oszacować liczbę EV we flocie oraz roczne zużycie energii.

**Konstrukcja:** Wykorzystano panel krajów europejskich, transformację logitową udziału EV i regresję OLS z efektami stałymi państw. Wariant scenariuszowy używa dwóch predyktorów: PKB per capita PPS i logarytmu punktów ładowania na 100 tys. mieszkańców. Relacja kosztu EV do samochodu benzynowego została oszacowana w wariantach porównawczych, ale nie jest predyktorem w trzech aktualnych scenariuszach. Etap polityki UE pozostaje informacją opisową i nie jest dodawany jako impuls.

Scenariusze są deterministyczną analizą wrażliwości opartą na trendach wejściowych PKB i infrastruktury, bez jawnego wymuszania ścieżki regulacyjnej UE. Nie przypisano im prawdopodobieństw ani przedziałów predykcji. Wynik należy interpretować jako projekcję warunkową, a nie pewną prognozę ani prognozę zgodności z celami regulacyjnymi.

Regulacje UE są omawiane jako kontekst, lecz ich wpływ nie jest osobno estymowany. Cele dotyczą średnich emisji CO₂ nowych pojazdów w flotach producentów; nie można ich bezpośrednio utożsamić z udziałem BEV+PHEV w rejestracjach w Polsce. Wymagałoby to odrębnego przełożenia celów emisyjnych na strukturę napędów i emisje poszczególnych typów pojazdów.

**Przepływ obliczeń:** panel danych → estymacja modelu udziału → ścieżki wejściowe 2026–2040 → prognoza udziału EV → przeliczenie udziału na nowe EV → kumulacja stanu floty EV → szacunek rocznego zużycia energii.

| Zmienna / wielkość | Rola w analizie | Użycie w aktualnym wariancie |
|--------------------|-----------------|------------------------------|
| Udział BEV+PHEV w nowych rejestracjach | Zmienna zależna | Modelowany logitem, wynik raportowany w procentach |
| PKB per capita PPS | Predyktor ekonomiczny | Poziom liniowy; przyszłe ścieżki trendu są kotwiczone w 2025 r. |
| Publiczne punkty ładowania na 100 tys. mieszkańców | Predyktor infrastrukturalny | Transformacja $\ln(1+L)$; przyszłe ścieżki oparte na krzywej logistycznej |
| Państwo | Efekt stały | Kontrola trwałych różnic między krajami; nie jest zmienną scenariuszową |
| Relacja kosztu EV do benzyny | Predyktor testowany porównawczo | Nie wchodzi do wybranej prognozy scenariuszowej; w rozszerzonym modelu z kosztem p = 0,527 |
| Etap polityki UE | Metadane opisowe | Bez impulsu i bez roli regresora w aktualnej prognozie |
| Liczba wszystkich nowych rejestracji | Wielkość pośrednia | Używana po prognozie udziału do obliczenia liczby nowych EV |
| Stan floty GUS | Kotwica modułu floty | Stan za 2024 r. po korekcie CEPiK |
| Przebieg, zużycie i straty ładowania | Założenia energetyczne | Używane wyłącznie do przeliczenia floty EV na roczne TWh |

---

## Etap 1: Przygotowanie danych

### 1.1 Źródła danych

| Źródło / zbiór projektu | Dane wykorzystywane w analizie | Okres danych | Zastosowanie |
|-------------------------|--------------------------------|--------------|--------------|
| AF Observatory / tabele panelowe projektu | Rejestracje BEV i PHEV, udziały w rejestracjach, ładowarki | głównie 2020–2025 | Panel adopcji EV i infrastruktury |
| Eurostat / panel projektu | PKB per capita w PPS | do 2025 r. | Predyktor ekonomiczny i ścieżki PKB |
| Dane cen energii, paliw i pojazdów w projekcie | Relacja kosztu EV do samochodu benzynowego | do 2025 r. | Test predyktora w modelach porównawczych |
| GUS, tabela `TRAN_1733_CTAB_20260913121634.csv` | Liczba samochodów osobowych w rejestrze | 1999–2024 | Kotwica całkowitej floty, po korekcie CEPiK |
| Tabela `tabela_samochody_panel.csv` | Flota i rejestracje BEV/PHEV oraz udziały | zależnie od państwa | Zmienna zależna, baza EV 2025 i szacunek wszystkich rejestracji |

### 1.2 Przygotowanie panelu danych

**Kroki:**
1. Pobranie danych z AF Observatory (Excel → CSV)
2. Czyszczenie: usunięcie brakujących wartości (NaN)
3. Normalizacja nazw krajów (polska → Polska, Niemcy → Niemcy, etc.)
4. Ujednolicenie jednostek (np. PKB w PPS, ładowarki na 100k mieszkańców)
5. Sortowanie: rok, kraj
6. Weryfikacja: sprawdzenie zakresu wartości (EV% ∈ [0, 100], PKB > 0, ładowarki ≥ 0)

**Wynik i próby analityczne:** panel podstawowy zawiera 547 wierszy dla 31 państw w latach 2008–2025. Po odrzuceniu braków dla zmiennej zależnej, PKB i relacji kosztu końcowa próba modelu podstawowego liczy 431 obserwacji dla 28 państw (2009–2025). Model rozszerzony z relacją kosztu obejmuje 154 obserwacje dla 27 państw (2020–2025). Wybrany model scenariuszowy bez kosztu wykorzystuje wszystkie obserwacje kompletne dla zmiennej zależnej, PKB i ładowarek: 171 obserwacji dla 30 państw (2020–2025). Liczebności zależą od konkretnego zestawu wymaganych zmiennych i nie należy ich utożsamiać z pełnym iloczynem liczby państw i lat.

---

## Etap 2: Eksploracja i walidacja

### 2.1 Analiza opisowa
**Statystyki zmiennych w próbie kompletnych obserwacji modelu rozszerzonego (2020–2025, n = 154, 27 państw):**

| Zmienna | Minimum | Średnia | Maksimum | Odchylenie standardowe |
|---------|--------:|--------:|---------:|-----------------------:|
| Udział EV w nowych rejestracjach (%) | 1,20 | 18,32 | 71,07 | 15,87 |
| PKB per capita (PPS) | 17 473 | 38 143 | 99 621 | 16 465 |
| Relacja kosztu EV do benzyny | 0,109 | 0,380 | 0,642 | 0,107 |
| Punkty ładowania na 100 tys. mieszkańców | 2,45 | 138,29 | 1 124,10 | 200,99 |

Wartości dotyczą obserwacji kompletnych dla zmiennej zależnej, PKB, relacji kosztu i ładowarek. Z tego względu nie są to statystyki wszystkich dostępnych obserwacji panelowych.

### 2.2 Korelacje zmiennych
Korelacje Pearsona w tej samej próbie kompletnych obserwacji:

| Zmienna | Udział EV | PKB PPS | Relacja kosztu | Ładowarki |
|---------|----------:|--------:|---------------:|----------:|
| Udział EV | 1,000 | 0,500 | 0,196 | 0,769 |
| PKB PPS | 0,500 | 1,000 | 0,312 | 0,443 |
| Relacja kosztu | 0,196 | 0,312 | 1,000 | 0,120 |
| Ładowarki | 0,769 | 0,443 | 0,120 | 1,000 |

Korelacje są opisowe i nie identyfikują wpływu przyczynowego. Związek udziału EV z infrastrukturą jest w tej próbie wyraźnie dodatni; wynik uzasadnia sprawdzenie ładowarek jako predyktora, ale sam w sobie nie dowodzi, że rozbudowa infrastruktury powoduje wzrost adopcji.

---

## Etap 3: Transformacja zmiennych

### 3.1 Transformacja logitowa zmiennej zależnej
Zmienną zależną jest udział BEV i PHEV łącznie w nowych rejestracjach. Udział procentowy dzieli się przez 100, a następnie przekształca:
$$\operatorname{logit}(p)=\ln\left(\frac{p}{1-p}\right), \qquad p=\frac{\text{udział EV w procentach}}{100}$$

Wartości graniczne są ograniczane do przedziału $[10^{-6},1-10^{-6}]$, aby uniknąć logarytmu z zera. Po estymacji przewidywany logit jest przekształcany z powrotem funkcją sigmoid:
$$\widehat{p}=\frac{1}{1+\exp(-\widehat{y})}$$

Transformacja ogranicza przewidywany udział do przedziału (0%, 100%). Sama nie gwarantuje kształtu S w czasie; kształt prognozy wynika z wartości i ścieżek predyktorów.

**Implementacja w Pythonie:**
```python
def logit(udzial):
    udzial = udzial.clip(1e-6, 1 - 1e-6)  # Unika log(0)
    return np.log(udzial / (1 - udzial))

dane["logit_ev"] = logit(dane["procent_ev_w_nowych_rejestracjach"] / 100)
```

### 3.2 Transformacja zmiennych objaśniających
W modelu scenariuszowym PKB per capita PPS jest używany w poziomach, a liczba publicznych punktów ładowania jest transformowana jako $\ln(1+L)$, gdzie $L$ to punkty na 100 tys. mieszkańców. Dodanie 1 pozwala zachować definicję dla obserwacji z zerową infrastrukturą. Relacja kosztu jest używana bez transformacji w modelach porównawczych, ale nie występuje w macierzy predyktorów aktualnego modelu scenariuszowego.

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
**Estymator:** OLS z zestawem zmiennych zero-jedynkowych dla państw. Jedno państwo jest kategorią odniesienia; pozostałe efekty stałe kontrolują niezmienne międzykrajowe różnice. Końcowe dopasowanie wariantu podstawowego wykorzystuje 431 kompletnych obserwacji z lat 2009–2025 dla 28 państw. Wariant rozszerzony estymuje się na 154 kompletnych obserwacjach z lat 2020–2025 dla 27 państw.

W końcowych tabelach współczynniki estymowano z odpornymi błędami standardowymi klastrowanymi według państwa. Wartości $z$, p-value i przedziały ufności opierają się na tej macierzy kowariancji. Walidator historyczny estymuje modele OLS na okresie treningowym 2020–2023, bez klastrowania błędów; jego wyniki służą wyłącznie porównaniu predykcji poza próbą.

### 4.3 Wyniki modelu uproszczonego
**Współczynniki końcowego dopasowania:**
| Parametr | Współczynnik | Błąd standardowy | z | p-value | 95% przedział ufności |
|----------|-------------:|-----------------:|--:|--------:|-----------------------:|
| Stała | -20,2761 | 2,9999 | -6,7589 | 1,39e-11 | [-26,1558; -14,3963] |
| PKB per capita PPS | 0,0003540 | 0,0000974 | 3,6330 | 0,000280 | [0,0001630; 0,0005449] |
| Relacja kosztu EV do benzyny | 6,3632 | 4,5045 | 1,4126 | 0,1578 | [-2,4655; 15,1918] |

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
| Parametr | Współczynnik | Błąd standardowy | z | p-value | 95% przedział ufności |
|----------|-------------:|-----------------:|--:|--------:|-----------------------:|
| Stała | -5,9469 | 0,3947 | -15,0672 | 2,66e-51 | [-6,7205; -5,1733] |
| PKB per capita PPS | 0,00005168 | 0,00000846 | 6,1068 | 1,02e-09 | [0,00003509; 0,00006827] |
| Relacja kosztu EV do benzyny | 0,3190 | 0,5044 | 0,6325 | 0,5271 | [-0,6696; 1,3076] |
| Log(1 + punkty ładowania / 100 tys. mieszkańców) | 0,4184 | 0,0516 | 8,1103 | 5,05e-16 | [0,3173; 0,5195] |

Model obejmuje 154 obserwacje z lat 2020–2025 i 27 państw. R² w próbie estymacyjnej wynosi 0,9536. PKB i infrastruktura są istotne statystycznie; relacja kosztu nie jest istotna (p = 0,5271). R² próby estymacyjnej nie jest miarą jakości prognozy poza próbą.

### 5.5 Wariant użyty w scenariuszach wejściowych

Aktualny skrypt scenariuszowy estymuje model z PKB per capita PPS i logarytmem liczby punktów ładowania, bez relacji kosztu jako regresora. Po usunięciu niepotrzebnego wymogu kompletności danych o koszcie model wykorzystuje 171 kompletnych obserwacji dla 30 państw z lat 2020–2025.

| Parametr | Współczynnik | Błąd standardowy | z | p-value | 95% przedział ufności |
|----------|-------------:|-----------------:|--:|--------:|-----------------------:|
| Stała | -5,6553 | 0,4409 | -12,8271 | 1,16e-37 | [-6,5195; -4,7912] |
| PKB per capita PPS | 0,00003779 | 0,00000836 | 4,5223 | 6,12e-06 | [0,00002141; 0,00005417] |
| Log(1 + punkty ładowania / 100 tys. mieszkańców) | 0,5062 | 0,0703 | 7,2043 | 5,83e-13 | [0,3685; 0,6439] |

R² tego dopasowania wynosi 0,9399 w próbie estymacyjnej. Błędy standardowe są odporne i klastrowane na poziomie państwa. Współczynniki opisują zależności warunkowe w panelu i nie powinny być interpretowane jako dowód przyczynowości.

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

**Model rozszerzony (z relacją kosztu i ładowarkami):**
| Metryka | Wartość |
|---------|---------|
| R² (test) | 0.805 |
| MAE | 5.44 p.p. |
| RMSE | 7.88 p.p. |
| Obserwacje testowe | 53 |

### 6.3 Wnioski z walidacji
Model z PKB, relacją kosztu i ładowarkami uzyskał niższy błąd testowy niż wariant podstawowy w zastosowanym podziale czasowym. Jest to porównanie predykcyjne, nie dowód przyczynowego wpływu infrastruktury. Wyniki tej walidacji dotyczą modeli z relacją kosztu, a nie bezpośrednio końcowego wariantu scenariuszowego.

Porównanie wariantów z kosztem i bez kosztu wykonano także na identycznej próbie, aby oddzielić wpływ specyfikacji od wpływu brakujących danych. Trening obejmuje lata 2020–2023, a test lata 2024–2025.

| Próba i model | R² trening | R² test | MAE test (p.p.) | RMSE test (p.p.) | Obserwacje trening/test |
|---------------|-----------:|--------:|----------------:|-----------------:|-----------------------:|
| Wspólna próba, z relacją kosztu | 0,9630 | 0,8053 | 5,44 | 7,88 | 101 / 53 |
| Wspólna próba, bez relacji kosztu | 0,9623 | 0,8196 | 5,26 | 7,58 | 101 / 53 |
| Pełna próba bez kosztu | 0,9609 | 0,7818 | 6,66 | 10,25 | 113 / 58 |

Na wspólnej próbie wariant bez kosztu uzyskał nieco lepsze metryki testowe. W modelu z kosztem jego współczynnik nie był istotny (p = 0,3507). Różnice są niewielkie i nie dowodzą, że koszty nie mają znaczenia; uzasadniają natomiast wybór prostszego wariantu bez kosztu do scenariuszy. Pełnopróbowa walidacja bez kosztu obejmuje więcej państw i obserwacji, dlatego jej metryk nie należy porównywać bezpośrednio z wynikami wspólnej próby.

**Dodatkowy test kroczący dla Polski:** dla każdego roku bazowego model bez relacji kosztu (na próbie wspólnej, czyli obserwacjach z kompletną relacją kosztu) estymowano do tego roku i prognozowano kolejny rok; wyniki zapisano w `test_kroczacy_polska.csv` (skrypt `kontrole_odpornosci_i_wrazliwosci.py`). W wariancie kalibrowanym do prognozy logitowej dodawano resztę z ostatniego roku bazowego.

| Rok bazowy → testowy | Rzeczywisty udział | Bez korekty | Z korektą reszty |
|---------------------|------------------:|------------:|-----------------:|
| 2022 → 2023 | 6,34% | 5,95% | 7,18% |
| 2023 → 2024 | 5,70% | 8,23% | 8,58% |
| 2024 → 2025 | 12,96% | 9,21% | 7,49% |

MAE/RMSE wyniosły 2,22/2,62 p.p. bez korekty oraz 3,06/3,60 p.p. z korektą. Test zawiera tylko trzy prognozy jednoroczne, dlatego ma charakter diagnostyczny, a nie rozstrzygający. Ponieważ korekta nie poprawiła wyniku, prognozę 2026–2040 pozostawiono niekorygowaną; obserwację z 2025 r. pokazuje się osobno.

**Odporność wybranego modelu scenariuszowego.** Poprzedni test odporności (`test_odpornosc_modelu_ev.csv`) dotyczy modelu z relacją kosztu, którego próba nie zawiera Norwegii, dlatego wariant „bez Norwegii” jest w nim identyczny z pełną próbą. Odporność wybranego modelu (171 obserwacji, 30 państw) sprawdzono osobno, wyłączając kolejno państwa o wysokiej adopcji EV i przeliczając prognozę dla Polski na 2040 r. przy tych samych ścieżkach wejściowych.

| Wyłączone państwo | Współczynnik ln(1+L) | 2040 ostrożny | 2040 bazowy | 2040 przyspieszony |
|---|---:|---:|---:|---:|
| brak (pełna próba) | 0,5062 | 30,8% | 38,4% | 46,8% |
| Norwegia | 0,4679 | 32,0% | 40,5% | 50,1% |
| Holandia | 0,5089 | 30,5% | 37,9% | 46,2% |
| Dania | 0,5023 | 30,4% | 37,8% | 46,2% |
| Szwecja | 0,5070 | 30,7% | 38,3% | 46,7% |
| Finlandia | 0,5006 | 30,4% | 37,9% | 46,2% |
| Luksemburg | 0,5126 | 30,6% | 38,0% | 46,3% |

Współczynnik infrastruktury pozostaje dodatni po wyłączeniu każdego z państw, a prognoza 2040 zmienia się najbardziej po wyłączeniu Norwegii (o 1,2–3,3 p.p. w górę). Wyniki: `wyniki/wyniki_modelu/test_odpornosc_modelu_scenariuszowego.csv`.


---

## Etap 7: Konstrukcja scenariuszy

### 7.1 Problem: Model bazowy jest statyczny
Model statystyczny wymaga przyszłych wartości zmiennych objaśniających. Zbudowano trzy scenariusze trendowe ścieżek PKB i infrastruktury ładowania, bez dodawania osobnego impulsu polityki UE.

W przyjętych regulacjach, w tym w [rozporządzeniu (UE) 2023/851](https://eur-lex.europa.eu/eli/reg/2023/851/oj/eng), określono cele redukcji średnich emisji CO₂ nowych samochodów i furgonetek. Nie są one tożsame z docelowym udziałem BEV+PHEV w polskich rejestracjach: PHEV mogą emitować CO₂, a zgodność ocenia się na poziomie flot producentów. [Rozporządzenie (UE) 2025/1214](https://eur-lex.europa.eu/eli/reg/2025/1214/oj/eng) wprowadziło elastyczność rozliczania lat 2025–2027, zachowując cele redukcji. Z tego względu nie narzucono mechanicznie udziału 100% EV w konkretnym roku. Przed złożeniem pracy należy zweryfikować, czy przegląd regulacji przewidziany na 2026 r. doprowadził do dalszych zmian.

Prezentowane wyniki są zatem scenariuszami trendowymi bez jawnego ograniczenia regulacyjnego. Nie należy interpretować ich jako ścieżki zgodnej z celami UE ani jako oceny prawdopodobieństwa ich realizacji.

### 7.2 Trzy scenariusze
| Scenariusz | Okno estymacji trendu PKB | Nachylenie (PPS/os./rok) | Mnożnik przyrostu ładowarek |
|-----------|--------------------------|-------------------------:|----------------------------:|
| Ostrożny | 2008–2025 | 1 075,00 | 0,75 |
| Bazowy | 2015–2025 | 1 460,78 | 1,00 |
| Przyspieszony | 2020–2025 | 1 904,91 | 1,25 |

Wszystkie ścieżki PKB mają wspólną kotwicę z 2025 r. (33 816,5 PPS na mieszkańca). Nachylenie $b_s$ jest estymowane liniowo na wskazanym oknie, a przyszły poziom oblicza się jako:
$$PKB_{t,s}=PKB_{2025}+b_s(t-2025).$$

Liczbę punktów ładowania opisuje funkcja logistyczna:
$$L^*(t)=\frac{K}{1+\exp[-r(t-t_0)]}.$$
Parametry $K$, $r$ i $t_0$ dopasowuje się do polskich obserwacji z lat 2020–2025 metodą nieliniowych najmniejszych kwadratów (`scipy.optimize.curve_fit`). Wartości startowe wynoszą $K=300$, $r=0,5$, $t_0=2028$; ograniczenia dopasowania: $K\in[50,10000]$, $r\in[0,01,3]$, $t_0\in[2010,2050]$. Dopasowanie bieżącego zbioru daje w przybliżeniu $K=238,93$, $r=0,4992$, $t_0=2028,22$. Prognozowany przyrost ponad obserwowany poziom z 2025 r. jest mnożony przez $m_s$:
$$L_{t,s}=L_{2025}+m_s\max(L^*(t)-L^*(2025),0).$$
Poziom ładowarek w 2025 r. wynosi 39,786 punktu na 100 tys. mieszkańców. Mnożniki 0,75/1,00/1,25 oznaczają odpowiednio przyrost wolniejszy o 25%, bazowy i szybszy o 25%; są założeniami analizy wrażliwości, a nie wartościami oszacowanymi z danych ani prawdopodobieństwami scenariuszy.

Kontrola zewnętrzna scenariuszy: przy bazowej ścieżce PKB same mnożniki 0,75–1,25 dają udział EV w 2040 r. 35,6–40,6%. Punkty ładowania w 2030 r. (ok. 50 / 62 / 74 tys.) to 57–85% celu z Krajowych ram polityki (86 949), a floty EV w 2040 r. (3,00 / 3,53 / 4,13 mln) są zbliżone do założeń KPEiK (WEM 3,01, WAM 4,26 mln). Nie jest to niezależna walidacja.

Etap polityki UE pozostaje w danych jako informacja opisowa. Osobny skrypt scenariuszy impulsowych zachowano, ale nie jest on źródłem wyników przedstawionych poniżej.

### 7.3 Matematyka scenariuszy
Dla Polski prognozowany logit udziału EV wynosi:
$$\widehat{y}_{t,s}=\widehat{\beta}_0+\widehat{\beta}_1PKB_{t,s}+\widehat{\beta}_2\ln(1+L_{t,s})+\widehat{\alpha}_{PL},$$
a prognozowany udział w procentach:
$$\widehat{p}_{t,s}=\frac{100}{1+\exp(-\widehat{y}_{t,s})}.$$
Scenariusze wykorzystują te same współczynniki modelu; różnią się wyłącznie ścieżkami PKB i ładowarek. Nie stosuje się korekty reszty ani impulsu regulacyjnego. Rzeczywista wartość 12,96% w 2025 r. jest przedstawiona oddzielnie. Niekorygowana prognoza rozpoczyna się w 2026 r. i może być niższa od obserwacji z 2025 r.

### 7.4 Wyniki scenariuszowe (punkt bazowy 2025 i prognoza 2026–2040)
| Rok | Ostrożny | Bazowy | Przyspieszony |
|-----|---------:|-------:|--------------:|
| 2025 (obserwacja) | 12,96% | 12,96% | 12,96% |
| 2026 | 11,9% | 12,5% | 13,1% |
| 2030 | 20,1% | 23,2% | 26,4% |
| 2035 | 26,3% | 31,7% | 37,7% |
| 2040 | 30,8% | 38,4% | 46,8% |

Wyniki opisują ekstrapolację zależności historycznych przy założonych ścieżkach PKB i ładowarek. Nie wymuszają zmian udziału napędów wynikających z celów regulacyjnych. W szczególności prognozowanego udziału BEV+PHEV nie należy utożsamiać z udziałem pojazdów spełniających cele emisyjne UE.

W 2040 r. PKB wynosi około 49 942 / 55 728 / 62 390 PPS na mieszkańca, a gęstość ładowarek 189 / 238 / 288 punktów na 100 tys. mieszkańców (ostrożny / bazowy / przyspieszony). Wyniki są warunkowe względem ścieżek wejściowych.

**Zewnętrzny punkt odniesienia:** podsumowanie raportu [PSNM „Polish EV Outlook 2025”](https://psnm.org/2025/raport/ile-samochodow-elektrycznych-na-polskich-drogach-do-2030-r/) wskazuje ok. 80 tys. rocznych rejestracji BEV do końca 2028 r. oraz ok. 697 tys. osobowych i dostawczych BEV w 2030 r. Jest to kontrola rzędu wielkości, nie bezpośrednia walidacja: nasz wynik obejmuje BEV+PHEV i dotyczy samochodów osobowych.

---

## Etap 8: Prognoza liczby EV dla Polski

### 8.1 Całkowita flota samochodów (2025–2040)
Obserwowany stan GUS za 2025 r. wynosi 24 356 010 samochodów osobowych (Bank Danych Lokalnych, zmienna 32561; pobrano 30.12.2026) i służy jako kotwica. Rok wcześniej, po czyszczeniu rejestru CEPiK, było ich 22 951 213. Szacowaną liczbę wszystkich nowych rejestracji wyznacza się z panelu samochodów jako iloraz liczby nowych EV i ich udziału w nowych rejestracjach. Do tych oszacowań z lat 2020–2024 dopasowuje się liniowy trend:
$$\widehat{R}_t=\max(\widehat{a}+\widehat{b}t,0).$$
Dopasowane nachylenie wynosi 27 589,97 pojazdu rocznie, a wartość trendu w 2025 r. wynosi 547 159,7 pojazdu (rzeczywista liczba rejestracji z danych EAFO: 597 593). Ten sam trend można zapisać z centrowaniem czasu względem 2025 r. jako:
$$\widehat{R}_t=\max\left(547\,159,7+27\,589,97(t-2025),0\right).$$
Prognozowana flota całkowita jest liczona kumulacyjnie od obserwowanego stanu z 2025 r.:
$$F_{2025}=24\,356\,010,\qquad \widehat{F}_t=\widehat{F}_{t-1}+\widehat{R}_t,\quad t=2026,\ldots,2040.$$
Wartość za 2025 r. jest zatem obserwacją GUS, a nie szacunkiem (we wcześniejszej wersji obliczeń było to 23 498 373, czyli stan z 2024 r. powiększony o trend rejestracji; zmiana podnosi całą ścieżkę o 857 637 samochodów). Korekta rejestru z 2024 r. pozostaje w danych historycznych jako jednorazowa zmiana poziomu i nie jest ekstrapolowana jako coroczny spadek.

| Rok | Szacowana całkowita flota | Prognozowane nowe rejestracje |
|---|---:|---:|
| 2025 | 24,36 mln (dane GUS) | 547 160 (wartość trendu, niewykorzystana w flocie) |
| 2030 | 27,51 mln | 685 110 |
| 2035 | 31,35 mln | 823 059 |
| 2040 | 35,87 mln | 961 009 |

W tej metodzie nie odejmuje się samochodów wycofanych z eksploatacji, więc długookresowy stan floty może być zawyżony. Nie uwzględnia się też przyrostu floty niezwiązanego z nowymi rejestracjami: w 2025 r. flota wzrosła o 1,40 mln, a nowych rejestracji było ok. 0,6 mln (różnica to m.in. rejestracje używanych aut z importu).

Konsekwencją liniowego trendu jest wzrost rocznych rejestracji z 547 tys. (2025) do 961 tys. (2040). Flota 35,9 mln odpowiadałaby wtedy ok. 983 samochodom na 1000 mieszkańców przy ludności Polski z 2025 r. (36,5 mln); w 2025 r. było to 667, a w 2024 r. 629 przy tej samej ludności. Wynik dla floty całkowitej jest więc górnym oszacowaniem. Założenie to podnosi także flotę EV, ponieważ nowe EV są iloczynem $\widehat{R}_t$ i udziału EV. Przy stałych rejestracjach na poziomie 2025 r. (547 tys.) flota EV w 2040 r. wynosi 2,13 / 2,49 / 2,88 mln (ostrożny / bazowy / przyspieszony) zamiast 3,00 / 3,53 / 4,13 mln, a energia 6,3 / 7,4 / 8,5 TWh zamiast 8,9 / 10,5 / 12,3 TWh; flota całkowita wynosi wtedy 32,6 mln (892 na 1000 mieszkańców). Wyniki: `wyniki/wyniki_modelu/wrazliwosc_floty_ev_na_rejestracje.csv` (skrypt `kontrole_odpornosci_i_wrazliwosci.py`).

### 8.2 Liczba EV we flocie
Stan początkowy EV w 2025 r. wynosi 235 300 pojazdów (BEV+PHEV). Dla każdego scenariusza $s$ nowe EV w roku $t$ oblicza się jako:
$$\widehat{N}^{\text{new}}_{EV,t,s}=\widehat{R}_t\cdot\frac{\widehat{p}_{t,s}}{100}.$$
Następnie nowe EV są dodawane do stanu poprzedniego roku:
$$\widehat{N}_{EV,2025,s}=235\,300,\qquad \widehat{N}_{EV,t,s}=\widehat{N}_{EV,t-1,s}+\widehat{N}^{\text{new}}_{EV,t,s}.$$
Obecna metoda nie odejmuje EV wycofywanych z eksploatacji. Prognoza całkowitej floty jest identyczna dla wszystkich scenariuszy; różnią się udział nowych EV i wynikająca z niego skumulowana liczba EV. Udział we flocie liczono względem floty całkowitej z 8.1.

| Scenariusz | 2030: EV / udział floty | 2035: EV / udział floty | 2040: EV / udział floty |
|---|---:|---:|---:|
| Ostrożny | 0,748 mln / 2,72% | 1,679 mln / 5,36% | 2,996 mln / 8,35% |
| Bazowy | 0,808 mln / 2,94% | 1,913 mln / 6,10% | 3,535 mln / 9,85% |
| Przyspieszony | 0,870 mln / 3,16% | 2,164 mln / 6,90% | 4,125 mln / 11,50% |

---

## Etap 9: Obliczenie zużycia energii

### 9.1 Parametry energetyczne

**Założenia jednostkowe:** roczny przebieg 15 000 km/pojazd, zużycie 18 kWh/100 km, straty ładowania 10%. Roczne zużycie z uwzględnieniem strat wynosi:
$$e_{EV}=\frac{15\,000}{100}\cdot18\cdot(1+0,10)=2\,970\text{ kWh/rok na pojazd}.$$

Wartość 18 kWh/100 km stosuje się jednolicie do BEV i PHEV, ponieważ liczba EV we flocie jest modelowana łącznie. Jest to uproszczenie: rzeczywiste zużycie energii z sieci przez PHEV zależy od udziału jazdy w trybie elektrycznym i może być niższe. Jeśli udział PHEV będzie malał, średnie zużycie na pojazd wzrośnie i częściowo zniweluje to zawyżenie. Parametrów nie zmieniano ani nie wprowadzano przedziału: przyjęto jedną wartość, a niżej opisana kontrola pokazuje, że jest ona górnym oszacowaniem.

**Kontrola założeń na danych (Eurostat, nrg_bal_c).** Zużycie energii elektrycznej w transporcie drogowym w Polsce (FC_TRA_ROAD_E, E7000; 1 ktoe = 11,63 GWh; dane w `dane_surowe\energia_transport\`) pomniejszono o stały poziom trolejbusów z lat 2000–2010 (ok. 21 GWh) i podzielono przez średnią flotę EV z początku i końca roku (EAFO). Otrzymano 3 165 / 2 809 / 2 978 / 2 486 kWh na pojazd w latach 2022–2025 (średnia 2 860, ważona flotą 2 750, bez odjęcia bazy 3 120). Statystyka obejmuje także dostawcze i autobusy, dlatego 2 970 kWh jest górnym oszacowaniem dla samochodów osobowych. Dla 2025 r. model daje 0,70 TWh (flota na koniec roku), 0,56 TWh (średnia flota) wobec 0,49 TWh w Eurostacie. Źródła parametrów: KOBiZE NID 2025 (przebieg ok. 14 tys. km EV), KPEiK Zał. 3 tab. 2.19 (21–23 kWh/100 km), Weiss i in. 2024 (19 ± 4 certyfikowane, 21 ± 4 rzeczywiste), Sears i in. 2014 oraz Apostolaki-Iosifidou i in. 2017 (straty ładowania). Przeliczenia są w `Walidacja\walidacja_liczb.py`.

**Przechowywanie:** Plik `zalozenia_zuzycia_energii_ev.csv`

### 9.2 Konwersja na TWh

$$E_{t,s}=\frac{\widehat{N}_{EV,t,s}\cdot2\,970}{10^9}\text{ TWh/rok}.$$

### 9.3 Roczne wyniki energetyczne
Szacowane roczne zużycie energii w wybranych latach wynosi:
| Scenariusz | 2025 (baza) | 2030 | 2035 | 2040 |
|---|---:|---:|---:|---:|
| Ostrożny | 0,70 TWh | 2,22 TWh | 4,99 TWh | 8,90 TWh |
| Bazowy | 0,70 TWh | 2,40 TWh | 5,68 TWh | 10,50 TWh |
| Przyspieszony | 0,70 TWh | 2,58 TWh | 6,43 TWh | 12,25 TWh |

Wartości oznaczają energię zużywaną w danym roku, a nie sumę energii za cały okres 2025–2040.

---

## Odtwarzalność

### Pliki używane w aktualnym wariancie

Poniższa lista dotyczy końcowego scenariusza trendowego bez jawnego wymuszania ścieżki regulacyjnej UE. Pliki z katalogu `wyniki/archiwum/starsze_scenariusze/` nie są źródłem aktualnych wyników.

| Etap | Plik | Rola |
|------|------|------|
| Dane | `dane_przetworzone/panele_analityczne/panel_analityczny_rozszerzony.csv` | Panel EV, PKB i ładowarek używany do estymacji modelu scenariuszowego |
| Dane | `dane_przetworzone/panele_analityczne/panel_analityczny_podstawowy.csv` | Historyczny panel udziału EV i dane do trendów PKB |
| Dane | `dane_przetworzone/tabele_panelowe/tabela_ladowarki_panel.csv` | Historia infrastruktury ładowania w Polsce |
| Dane | `dane_przetworzone/tabele_panelowe/tabela_samochody_panel.csv` | Flota EV, rejestracje i udział EV |
| Dane | `dane_surowe/rejestracje_i_flota/TRAN_1733_CTAB_20260913121634.csv` | Kotwica GUS dla całkowitej floty samochodów osobowych |
| Założenia | `dane_przetworzone/scenariusze/zalozenia_zuzycia_energii_ev.csv` | Parametry przeliczenia floty EV na TWh |
| Model | `skrypty/02_modelowanie/prognozuj_scenariusze_wejsciowe_ev.py` | Estymacja i prognoza udziału EV w trzech scenariuszach |
| Model | `skrypty/02_modelowanie/prognozuj_calkowita_flote_samochodow.py` | Prognoza całkowitej floty i nowych rejestracji |
| Model | `skrypty/02_modelowanie/polacz_scenariusze_wejsciowe_flota_energia.py` | Połączenie udziałów EV, floty i energii |
| Walidacja | `skrypty/02_modelowanie/walidacja_historyczna_modeli_ev.py` | Walidacja czasowa modeli |
| Walidacja | `skrypty/02_modelowanie/porownaj_model_z_relacja_kosztu.py` | Porównanie wariantu z kosztem i bez kosztu |

Modele `prognozuj_udzial_ev.py`, `prognozuj_udzial_ev_z_ladowarkami.py` i `prognozuj_udzial_ev_z_ladowarkami_bez_relacji.py` są wcześniejszymi wariantami estymacyjnymi. Nie tworzą aktualnego pliku scenariuszy i nie powinny być traktowane jako główne źródło wyników w rozdziale.

### Kolejność odtwarzania

Aktualny łańcuch obliczeń można odtworzyć w następującej kolejności:

1. Przygotowanie tabel i paneli: skrypty w `skrypty/01_przygotowanie_danych/`.
2. Prognoza udziału EV i ścieżek wejściowych: `skrypty/02_modelowanie/prognozuj_scenariusze_wejsciowe_ev.py`.
3. Prognoza całkowitej floty samochodów, zakotwiczona w GUS 2024: `skrypty/02_modelowanie/prognozuj_calkowita_flote_samochodow.py`.
4. Połączenie scenariuszy udziału, floty EV i energii: `skrypty/02_modelowanie/polacz_scenariusze_wejsciowe_flota_energia.py`.

W praktyce skrypty należy uruchamiać w katalogu głównym workspace z użyciem interpretera projektu:

```powershell
.\.venv\Scripts\python.exe .\Magisterka_Uporzadkowana\10_nowy_model\skrypty\02_modelowanie\prognozuj_scenariusze_wejsciowe_ev.py
.\.venv\Scripts\python.exe .\Magisterka_Uporzadkowana\10_nowy_model\skrypty\02_modelowanie\prognozuj_calkowita_flote_samochodow.py
.\.venv\Scripts\python.exe .\Magisterka_Uporzadkowana\10_nowy_model\skrypty\02_modelowanie\polacz_scenariusze_wejsciowe_flota_energia.py
```

Główne tabele wynikowe to `prognoza_scenariusze_wejsciowe_ev_2026_2040.csv`, `prognoza_calkowitej_flota_samochodow_2025_2040.csv` i `prognoza_scenariusze_wejsciowe_flota_energia_ev_2025_2040.csv`, zapisane w `wyniki/wyniki_modelu/`. Wyniki walidacji i porównania modeli są zapisane odpowiednio w `walidacja_historyczna_modeli_ev.csv` i `porownanie_modeli_relacja_kosztu.csv`. Starsze wyniki impulsu UE są zachowane w `wyniki/archiwum/starsze_scenariusze/` i nie stanowią aktualnego wariantu prognozy.

---

## Podsumowanie

### Kluczowe etapy modelu:
1. Przygotowanie panelu i transformacja logitowa udziału EV w nowych rejestracjach.
2. Porównanie modeli z PKB, relacją kosztu i infrastrukturą ładowania; uwzględnienie efektów stałych państw.
3. Walidacja czasowa na danych 2024–2025 oraz dodatkowy, ograniczony test kroczący dla Polski.
4. Konstrukcja trzech scenariuszy wejściowych przez zmianę trendu PKB i tempa przyrostu infrastruktury.
5. Przeliczenie udziału EV na liczbę EV we flocie i roczne zapotrzebowanie energetyczne przy wspólnym stanie bazowym 2025.

### Główne wnioski:
Warianty z ładowarkami uzyskały lepsze metryki testowe od modelu podstawowego w głównej walidacji. Na identycznej próbie wariant scenariuszowy bez relacji kosztu uzyskał nieco lepsze metryki niż wariant z kosztem, którego współczynnik nie był istotny statystycznie; wynik nie dowodzi braku wpływu kosztów. Aktualne scenariusze różnicują PKB i infrastrukturę, a nie dodają impulsu UE. Są analizą wrażliwości, nie rozkładem prawdopodobieństwa. Prognozowana flota EV wynosi 0,748–0,870 mln w 2030 r. i 2,996–4,125 mln w 2040 r.; wartości nie uwzględniają wycofywania pojazdów. Roczne zużycie energii w 2040 r. wynosi 8,90–12,25 TWh przy przyjętych założeniach jednostkowych.

# ROZDZIAŁ 4: OPRACOWANIE MODELU PROGNOSTYCZNEGO ADOPCJI POJAZDÓW EV W POLSCE DO 2040 ROKU

## 4.1 Wstęp

### 4.1.1 Cel modelu
Niniejszy rozdział opisuje panelowy model prognostyczny udziału samochodów elektrycznych w nowych rejestracjach w Polsce do 2040 r. Model estymowano na danych państw europejskich z wykorzystaniem transformacji logitowej i efektów stałych państw. Oceniono wariant podstawowy, wariant z infrastrukturą i relacją kosztu oraz wariant użyty do aktualnych scenariuszy wejściowych.

Wariant scenariuszowy wykorzystuje PKB per capita w standardzie PPS oraz logarytm liczby publicznych punktów ładowania na 100 tys. mieszkańców. Relacja kosztu EV do samochodu benzynowego została sprawdzona w modelach porównawczych, ale nie jest predyktorem w tym wariancie. Etap polityki UE nie jest dodawany jako impuls do prognozy; pozostaje zmienną opisową.

Wynikiem modelu jest udział EV w nowych rejestracjach. Przeliczenie udziału na liczbę samochodów we flocie wymaga osobnego połączenia z prognozą całkowitych rejestracji i przyjęcia założeń o wycofywaniu pojazdów.

---

### 4.1.2 Zakres czasowy

W analizie rozróżniono okres walidacji historycznej, końcowe dopasowanie modelu oraz okres prognozy:

**1) Walidacja historyczna**
- **Zbiór treningowy:** lata 2020–2023; na tych danych oszacowano współczynniki użyte do walidacji.
- **Zbiór testowy:** lata 2024–2025; posłużył do oceny predykcji poza próbą treningową.
- **Wyniki:** model podstawowy uzyskał MAE 7,15 p.p. i RMSE 10,99 p.p. na 54 obserwacjach, a model z ładowarkami MAE 5,44 p.p. i RMSE 7,88 p.p. na 53 obserwacjach. Różnica liczby obserwacji wynika z dostępności kompletnych danych wymaganych przez dany wariant modelu.

**2) Końcowe dopasowanie modelu**
- Do obliczenia prognozy końcowej model podstawowy jest estymowany na 431 kompletnych obserwacjach z lat 2009–2025 dla 28 państw. Model rozszerzony, wymagający dodatkowo danych o ładowarkach, jest estymowany na 154 kompletnych obserwacjach z lat 2020–2025 dla 27 państw.
- Współczynniki z tych dopasowań są używane do prognozowania przyszłych wartości. Wyniki walidacji z punktu 1 pochodzą z odrębnych estymacji: w nich lata 2024–2025 pozostają poza próbą treningową.

**3) Okres prognostyczny (2026–2040)**
- **Długość:** 15 lat.
- **Zakres:** trzy scenariusze wejściowe: ostrożny, bazowy i przyspieszony.
- **Lata prezentacji wyników:** 2026, 2030, 2035 i 2040.
- Scenariusze różnią się trendem PKB w Polsce oraz mnożnikiem przyrostu infrastruktury ładowania; nie stosują dodatkowego impulsu UE.

---

### 4.1.3 Charakterystyka danych

#### 4.1.3.1 Źródła danych

| Dane | Źródło | Pokrycie | Częstotliwość | Status |
|------|--------|---------|--------------|--------|
| **EV% w nowych rejestracjach** | AF Observatory (Associação para o Desenvolvimento da Mobilidade Elétrica) | 27 krajów europejskich | Roczna | Rzeczywiste 2020–2025 |
| **Liczba ładowarek (AC + DC)** | AF Observatory, ACEA, Komisja Europejska | 27 krajów | Roczna | Rzeczywiste 2020–2025 |
| **PKB per capita (PPS)** | Eurostat (European Commission) | 27 krajów | Roczna | Szacunkowe dla 2024–2025, rzeczywiste 2020–2023 |
| **Ceny paliw i energii** | Bloomberg, PZPM (Polska Związek Producentów Samochodów), AF Observatory | 27 krajów | Średnie roczne | Rzeczywiste 2020–2025 |
| **Flota samochodów (Polska)** | GUS (Główny Urząd Statystyczny) | Polska | Roczna | 1999–2024 |

#### 4.1.3.2 Zmienne kluczowe — zakresy i jednostki

**Zmienna zależna:**
- **EV% w nowych rejestracjach** (procent elektrycznych vs wszystkich nowych aut)
  - Zakres (2020–2025): 0.5% do 88.3%
  - Polska 2025: 12.96%
  - Średnia europejska 2025: ~23%
  - Transformacja: logit (szczegóły w sekcji 4.2.2)

**Zmienne niezależne:**
- **PKB per capita (PPS, EUR):** 8,500–99,500 EUR (cross-country variation)
  - Polska 2025: ~33,816 EUR (powyżej średniej UE10 poniżej średniej UE27)
  - Wzrost Polska 1999–2025: +145% (z ~13,500)
  
- **Relacja ceny EV/paliwo (TCO ratio):** 0.11–2.10 (bezdymensjonalna)
  - Polska 2025: 0.483 (EV droższy, koszty paliwa niższe niż średnia UE)
  - Niska wartość = EV tansze, wysoka = paliwo tansze
  
- **Ładowarki na 100k mieszkańców:** 2–840 (szt./100k)
  - Polska 2025: ~40 ładowarek/100k (poniżej średniej UE ~120)
  - Dania 2025: ~840 (lider europejski)
  - Wzrost 2020→2025: +850% (z ~4.7 na ~40)

#### 4.1.3.3 Jakość i kompletność danych

**Dane treningowe (2020–2023):**
- ✓ Kompletność: 96–99% dla wszystkich zmiennych po drop NA
- ⚠️ Polska 2020–2021: ładowarki szacunkowe (mniej dokładne)
- ✓ Weryfikacja krzyżowa: zakresy zgodne z ACEA i IEA

**Dane testowe (2024–2025):**
- ✓ Rzeczywiste dla EV%, PKB, ładowarek
- ⚠️ Anomalia 2024 w Polsce: EV% spadł z 6.34% (2023) na 5.70% (2024) — lokalny szok (wyjaśnienie w 4.5.3)
- ✓ 2025: ostatni dostępny rok pełnych danych panelowych

**Dane prognostyczne (2026–2040):**
- PKB: trzy liniowe trendy historyczne zakotwiczone w wartości Polski z 2025 r.
- Ładowarki: krzywa logistyczna dopasowana do danych Polski z lat 2020–2025; przyszły przyrost jest mnożony przez 0,75, 1,00 lub 1,25.
- Scenariusze są warunkową analizą wrażliwości, a nie prognozami o przypisanym prawdopodobieństwie.
- W prognozie nie dodaje się impulsu polityki UE ani prognozowanej relacji kosztu.

#### 4.1.3.4 Struktura danych panelowych
W analizie wykorzystano dwa panele analityczne, ponieważ model rozszerzony wymaga kompletnej informacji o infrastrukturze ładowania:

- **Panel podstawowy:** po odrzuceniu niekompletnych obserwacji do końcowego dopasowania pozostało 431 obserwacji z lat 2009–2025 i 28 państw.
- **Panel rozszerzony:** do końcowego dopasowania pozostało 154 obserwacje z lat 2020–2025 i 27 państw.
- **Walidacja historyczna:** wykorzystuje osobny podział czasowy: trening 2020–2023 oraz test 2024–2025. Liczba obserwacji testowych wynosi 54 dla modelu podstawowego i 53 dla rozszerzonego.

Liczebności dotyczą obserwacji kompletnych dla zmiennych wymaganych przez dany wariant modelu. Różnice między panelami wynikają z zakresu dostępnych danych oraz dodatkowego wymogu kompletności zmiennej opisującej ładowarki.

**Heterogeniczność panelu:** duże różnice udziału EV między państwami oraz rozbieżności w warunkach gospodarczych, infrastrukturze i polityce uwzględniono przez efekty stałe państw.

## 4.2 Wyniki estymacji modeli
Wszystkie warianty mają tę samą zmienną zależną: logit udziału EV w nowych rejestracjach. Modele uwzględniają efekty stałe państw. W tabelach pokazano główne zmienne objaśniające; błędy standardowe w końcowych dopasowaniach są odporne i klastrowane na poziomie państwa. Polityka UE nie jest regresorem ani impulsem prognozowym. Wartości p i przedziały ufności dotyczą współczynników na skali logitowej.

### 4.2.1 Model podstawowy

Model podstawowy wykorzystuje 431 kompletnych obserwacji z lat 2009–2025 i 28 państw. Współczynnik PKB per capita jest istotny statystycznie na poziomie 5%, natomiast współczynnik relacji kosztu nie osiąga tego poziomu istotności.

| Zmienna | Współczynnik (β) | Błąd standardowy | z | p-value | 95% przedział ufności |
|---|---:|---:|---:|---:|---:|
| Stała | -20,2761 | 2,9999 | -6,7589 | 1,39e-11 | [-26,1558; -14,3963] |
| PKB per capita PPS | 0,0003540 | 0,0000974 | 3,6330 | 0,000280 | [0,0001630; 0,0005449] |
| Relacja kosztu EV do benzyny | 6,3632 | 4,5045 | 1,4126 | 0,1578 | [-2,4655; 15,1918] |

Miara dopasowania dla tego wariantu: R² = 0,5694.

### 4.2.2 Model rozszerzony

Model rozszerzony wykorzystuje 154 kompletne obserwacje z lat 2020–2025 i 27 państw. Istotne statystycznie są współczynniki PKB per capita oraz infrastruktury ładowania. Współczynnik relacji kosztu nie jest istotny statystycznie na poziomie 5%.

| Zmienna | Współczynnik (β) | Błąd standardowy | z | p-value | 95% przedział ufności |
|---|---:|---:|---:|---:|---:|
| Stała | -5,9469 | 0,3947 | -15,0672 | 2,66e-51 | [-6,7205; -5,1733] |
| PKB per capita PPS | 5,1681e-05 | 8,4629e-06 | 6,1068 | 1,02e-09 | [3,5094e-05; 6,8268e-05] |
| Relacja kosztu EV do benzyny | 0,3190 | 0,5044 | 0,6325 | 0,5271 | [-0,6696; 1,3076] |
| Log(1 + punkty ładowania na 100 tys. mieszkańców) | 0,4184 | 0,0516 | 8,1103 | 5,05e-16 | [0,3173; 0,5195] |

Miary dopasowania dla tego wariantu: R² = 0,9536, MAE = 2,20 p.p. i RMSE = 3,08 p.p. na próbie estymacyjnej.
Model obejmuje 154 obserwacje z lat 2020–2025 i 27 państw; R², MAE i RMSE są miarami dopasowania w próbie, a nie wynikami testowymi. Współczynnik kosztu nie jest istotny statystycznie na poziomie 5%.

### 4.2.3 Wariant scenariuszowy bez relacji kosztu

Wariant użyty do tworzenia trzech ścieżek wejściowych zawiera PKB per capita PPS i logarytm liczby ładowarek. Relacja kosztu nie jest regresorem; dostępność jej danych jest jednak wymagana przy doborze 154 kompletnych obserwacji, co zachowuje zgodność próby z porównywanym modelem rozszerzonym.

| Zmienna | Współczynnik (β) | Błąd standardowy | z | p-value |
|---|---:|---:|---:|---:|
| Stała | -5,8261 | 0,3014 | -19,3313 | 2,93e-83 |
| PKB per capita PPS | 5,1471e-05 | 8,6147e-06 | 5,9747 | 2,30e-09 |
| Log(1 + punkty ładowania na 100 tys. mieszkańców) | 0,4243 | 0,0534 | 7,9410 | 2,01e-15 |

Dopasowanie obejmuje 154 obserwacje z 27 państw i osiąga R² = 0,9534 w próbie estymacyjnej. Istotność statystyczna predyktorów nie oznacza sama w sobie związku przyczynowego. W osobnym teście wariant bez relacji kosztu uzyskał R² = 0,7818, MAE = 6,66 p.p. i RMSE = 10,25 p.p. na 58 obserwacjach, wobec R² = 0,8053, MAE = 5,44 p.p. i RMSE = 7,88 p.p. na 53 obserwacjach dla wariantu z kosztem. Ponieważ próby testowe nie są identyczne, nie jest to rozstrzygające porównanie. Nowa prognoza scenariuszowa używa wariantu bez kosztu dopasowanego na wspólnej próbie 154 obserwacji.

### 4.3 Konstrukcja scenariuszy wejściowych

Scenariusze różnią się dwiema ścieżkami wejściowymi:

| Scenariusz | Okno trendu PKB | Mnożnik przyrostu ładowarek |
|---|---|---:|
| Ostrożny | 2008–2025 | 0,75 |
| Bazowy | 2015–2025 | 1,00 |
| Przyspieszony | 2020–2025 | 1,25 |

Każda ścieżka PKB jest zakotwiczona w polskiej wartości z 2025 r. (33 816,5 PPS na mieszkańca). Infrastruktura opiera się na krzywej logistycznej dopasowanej do danych Polski z lat 2020–2025, zakotwiczonej w gęstości około 39,8 punktu na 100 tys. mieszkańców w 2025 r. Mnożnik dotyczy przyszłego przyrostu ponad poziom z 2025 r., a nie całego poziomu infrastruktury.

Prognozę modelu zakotwiczono w rzeczywistym udziale EV w Polsce w 2025 r. (12,96%) przez dodanie wspólnej korekty reszty modelu na skali logitowej. Korekta ta dopasowuje punkt startowy i nie stanowi impulsu polityki UE.

| Rok | Ostrożny | Bazowy | Przyspieszony |
|---|---:|---:|---:|
| 2026 | 15,2% | 15,9% | 16,7% |
| 2030 | 24,8% | 28,4% | 32,4% |
| 2035 | 32,9% | 39,8% | 47,3% |
| 2040 | 39,6% | 49,3% | 59,8% |

W 2040 r. ścieżki wejściowe osiągają odpowiednio: PKB 49 942 / 55 728 / 62 390 PPS na mieszkańca oraz 189 / 238 / 288 punktów ładowania na 100 tys. mieszkańców. Są to scenariusze wrażliwości, a nie prognozy probabilistyczne. Pliki wynikowe: [tabela scenariuszy](wyniki/wyniki_modelu/prognoza_scenariusze_wejsciowe_ev_2026_2040.csv), [wykres udziału EV](wyniki/wykresy/scenariusze_wejsciowe_ev_2020_2040.png) i [wykres ścieżek wejściowych](wyniki/wykresy/sciezki_wejsciowe_scenariuszy_ev_2020_2040.png).

### 4.4 Zakres prognozy i ograniczenia

Przedstawione wartości są prognozą udziału EV w nowych rejestracjach, nie liczbą EV we flocie. Aby obliczyć liczbę pojazdów, należy zastosować prognozowany udział do prognozy wszystkich nowych rejestracji, a następnie skumulować nowe EV z bazową liczbą EV. Obecny moduł liczebności opiera się na osobnej prognozie rejestracji i nie uwzględnia wycofywania EV; dotychczasowe wyniki liczby EV korzystają ze starszych scenariuszy impulsowych UE, dlatego nie są wynikami przedstawionych tu trzech scenariuszy wejściowych.

Warianty wejściowe są deterministycznymi założeniami analizy wrażliwości. Nie obejmują przedziałów predykcji ani oszacowanych prawdopodobieństw. Model panelowy kontroluje stałe różnice między państwami, lecz nie identyfikuje samodzielnie efektów przyczynowych. Relacja kosztu była testowana, ale w modelu rozszerzonym jej współczynnik nie był istotny statystycznie; pominięcie jej w scenariuszowym równaniu należy traktować jako decyzję specyfikacyjną, a nie dowód braku znaczenia kosztów.

Wartości R² obu modeli nie stanowią bezpośrednio porównywalnego testu przewagi jednego wariantu, ponieważ modele oszacowano na różnych okresach i liczbach obserwacji. Do porównania predykcyjnego służą wyniki walidacji historycznej, w której oba warianty oceniono na wydzielonych obserwacjach z lat 2024–2025.

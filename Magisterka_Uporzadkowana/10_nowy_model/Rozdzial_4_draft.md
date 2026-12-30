# ROZDZIAŁ 4: OPRACOWANIE MODELU PROGNOSTYCZNEGO ADOPCJI POJAZDÓW EV W POLSCE DO 2040 ROKU

## 4.1 Wstęp

### 4.1.1 Cel modelu
W niniejszym rozdziale przedstawiono model prognostyczny służący do oceny rozwoju rynku samochodów elektrycznych w Polsce do 2040 r. Model został oszacowany na podstawie danych panelowych dotyczących państw europejskich, z wykorzystaniem transformacji logitowej zmiennej zależnej oraz efektów stałych państw. W analizie porównano kilka specyfikacji, a następnie wybrano wariant wykorzystujący informacje o poziomie PKB per capita PPS i dostępności publicznej infrastruktury ładowania.

Głównym celem modelu jest oszacowanie trzech wzajemnie powiązanych wielkości. Pierwszą z nich jest udział pojazdów elektrycznych w nowych rejestracjach samochodów osobowych. Drugą stanowi liczba pojazdów EV w całej eksploatowanej flocie samochodów osobowych. Trzecią jest wynikające z tej liczby roczne zapotrzebowanie na energię elektryczną. Taka kolejność pozwala przełożyć obserwowane i prognozowane uwarunkowania rozwoju elektromobilności na wielkość istotną z punktu widzenia systemu elektroenergetycznego.

Wariant scenariuszowy wykorzystuje PKB per capita wyrażony w standardzie PPS oraz logarytm liczby publicznych punktów ładowania na 100 tys. mieszkańców. Relacja kosztu EV do samochodu benzynowego została sprawdzona w modelach porównawczych, lecz nie została włączona do końcowego równania prognostycznego. Regulacje Unii Europejskiej uwzględniono jako kontekst interpretacyjny, bez dodawania arbitralnego impulsu regulacyjnego do prognozowanej ścieżki.

Na potrzeby całego rozdziału przyjęto wspólną definicję pojazdów elektrycznych. Kategoria EV obejmuje łącznie samochody w pełni elektryczne (BEV, ang. *Battery Electric Vehicles*) oraz hybrydy typu plug-in (PHEV, ang. *Plug-in Hybrid Electric Vehicles*). Przyjęcie tej definicji umożliwia uwzględnienie pojazdów, które mogą korzystać z energii elektrycznej dostarczanej z sieci. Jednocześnie należy zaznaczyć, że BEV i PHEV różnią się sposobem użytkowania oraz rzeczywistym udziałem jazdy w trybie elektrycznym, co ma znaczenie przy interpretacji wyników energetycznych.

Model najpierw prognozuje udział EV w nowych rejestracjach, następnie łączy go z prognozą całkowitej liczby nowych rejestracji i wyznacza liczbę nowych pojazdów EV. Liczba ta jest kumulowana od obserwowanego stanu 2025 r., a następnie przeliczana na roczne zużycie energii. W podstawowym wariancie nie modeluje się wycofywania pojazdów z eksploatacji, dlatego wyniki dotyczące floty i energii należy interpretować jako warunkową projekcję w wariancie bez wycofań.

---

### 4.1.2 Zakres czasowy

W analizie rozróżniono okres walidacji historycznej, końcowe dopasowanie modelu oraz okres prognozy:

**1) Walidacja historyczna**
- **Zbiór treningowy:** lata 2020–2023; na tych danych oszacowano współczynniki użyte do walidacji.
- **Zbiór testowy:** lata 2024–2025; posłużył do oceny predykcji poza próbą treningową.
- **Wyniki:** model podstawowy uzyskał MAE 7,15 p.p. i RMSE 10,99 p.p. na 54 obserwacjach, a model z relacją kosztu i ładowarkami MAE 5,44 p.p. i RMSE 7,88 p.p. na 53 obserwacjach. Różnica liczby obserwacji wynika z dostępności kompletnych danych wymaganych przez dany wariant modelu.

**2) Końcowe dopasowanie modelu**
- Do obliczenia prognozy końcowej model podstawowy jest estymowany na 431 kompletnych obserwacjach z lat 2009–2025 dla 28 państw. Model rozszerzony z relacją kosztu obejmuje 154 kompletne obserwacje z lat 2020–2025 dla 27 państw. Wybrany wariant scenariuszowy bez kosztu wykorzystuje 171 obserwacji kompletnych dla zmiennej zależnej, PKB i ładowarek, z lat 2020–2025 dla 30 państw.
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
| **EV% w nowych rejestracjach** | European Alternative Fuels Observatory (EAFO), eksporty BEV i PHEV | 30 państw w próbie scenariuszowej (171 obserwacji) | Roczna | 2020–2025 |
| **Liczba ładowarek (AC + DC)** | EAFO, liczba punktów na koniec roku (Q4); przeliczenie na 100 tys. mieszkańców z użyciem ludności Eurostatu (`tps00001`) | 30 państw w próbie scenariuszowej | Roczna | 2020–2025 |
| **PKB per capita (PPS)** | Eurostat, `nama_10_pc`: PKB per capita w cenach bieżących, PPS (EU27 od 2020) | 31 państw | Roczna | 2008–2025; dane za 2025 r. wstępne (flaga „p”), m.in. dla Polski |
| **Ceny paliw i energii** | Eurostat `nrg_pc_204` (energia elektryczna dla gospodarstw domowych, pasmo 2 500–4 999 kWh, z podatkami); biuletyn olejowy UE (benzyna Euro 95, ceny z podatkami) | 31 państw | Średnie roczne | 2008–2025; używane wyłącznie w modelach porównawczych |
| **Flota samochodów (Polska)** | GUS (Główny Urząd Statystyczny) | Polska | Roczna | 1999–2024 |

#### 4.1.3.2 Zmienne kluczowe — zakresy i jednostki

Zakresy dotyczą próby scenariuszowej (171 obserwacji, 2020–2025).

**Zmienna zależna:**
- **EV% w nowych rejestracjach** (procent elektrycznych vs wszystkich nowych aut)
  - Zakres: 0,17% do 97,35% (Norwegia, 2025)
  - Polska 2025: 12,96%
  - Państwa panelu w 2025 r. (n = 29): mediana 20,1%, średnia nieważona 30,8%
  - Transformacja: logit (szczegóły w sekcji 4.3)

**Zmienne niezależne:**
- **PKB per capita (PPS):** 17 473–99 621 PPS
  - Polska 2025: 33 816,5 PPS (dane wstępne); 2020: 23 916,5 PPS (+41%)
  
- **Relacja kosztu EV do benzyny** (koszt 100 km na prąd przy 18 kWh / koszt 100 km na benzynie przy 7 l; koszty eksploatacji, nie pełne TCO): 0,109–0,642
  - Polska 2025: 0,483, czyli przejechanie 100 km na prąd kosztuje ok. 48% kosztu na benzynie (EV tańszy w eksploatacji)
  - Wartość poniżej 1 oznacza, że EV jest tańszy w eksploatacji; wartość rośnie, gdy prąd drożeje względem benzyny
  - Zmienna używana tylko w modelach porównawczych
  
- **Ładowarki na 100 tys. mieszkańców:** 1,6–1 124,1 (Holandia, 2025)
  - Polska 2025: 39,8 (mediana państw w 2025 r.: 119)
  - Dania 2025: 840
  - Wzrost Polski 2020→2025: +852% (z 4,2 do 39,8)

#### 4.1.3.3 Jakość i kompletność danych

- Panel ładowarek: 198 obserwacji (33 państwa × 2020–2025), z czego 8 bez wartości.
- Relacja kosztu: brak wartości dla 60 z 554 obserwacji (brak ceny paliw). Norwegii nie ma w próbach z relacją kosztu, dlatego występuje tylko w wariancie scenariuszowym.
- Polska ma komplet danych wszystkich zmiennych w latach 2020–2025.
- PKB za 2025 r. jest wstępny (flaga „p” Eurostatu); to wartość wyjściowa wszystkich ścieżek PKB w scenariuszach.
- Anomalia 2024 w Polsce: EV% spadł z 6,34% (2023) na 5,70% (2024), po czym w 2025 r. wzrósł do 12,96%.
- 2025 jest ostatnim rokiem danych panelowych.

**Dane prognostyczne (2026–2040):**
- PKB: trzy liniowe trendy historyczne zakotwiczone w wartości Polski z 2025 r.
- Ładowarki: krzywa logistyczna dopasowana do danych Polski z lat 2020–2025; przyszły przyrost jest mnożony przez 0,75, 1,00 lub 1,25.
- Scenariusze są warunkową analizą wrażliwości, a nie prognozami o przypisanym prawdopodobieństwie.
- Scenariusze są trendowe: nie dodaje się do równania regresji impulsu polityki UE ani prognozowanej relacji kosztu.

Cele UE dotyczą średnich emisji CO₂ nowych pojazdów w flotach producentów, a nie bezpośrednio udziału BEV+PHEV w rejestracjach w Polsce. Ponieważ PHEV mogą emitować CO₂, a model nie odwzorowuje emisji poszczególnych napędów ani mechanizmu zgodności producentów, celów regulacyjnych nie przeliczono mechanicznie na udział EV. Regulacje pozostają kontekstem interpretacyjnym, a nie osobnym ograniczeniem modelu.

#### 4.1.3.4 Struktura danych panelowych
W analizie wykorzystano dwa panele analityczne, ponieważ model rozszerzony wymaga kompletnej informacji o infrastrukturze ładowania:

- **Panel podstawowy:** po odrzuceniu niekompletnych obserwacji do końcowego dopasowania pozostało 431 obserwacji z lat 2009–2025 i 28 państw.
- **Panel rozszerzony z kosztem:** do końcowego dopasowania pozostało 154 obserwacje z lat 2020–2025 i 27 państw.
- **Wariant scenariuszowy bez kosztu:** po uwzględnieniu kompletności tylko dla zmiennej zależnej, PKB i ładowarek wykorzystano 171 obserwacji z lat 2020–2025 i 30 państw.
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

Wariant użyty do tworzenia trzech ścieżek wejściowych zawiera PKB per capita PPS i logarytm liczby ładowarek. Relacja kosztu nie jest regresorem ani warunkiem kompletności próby; model obejmuje 171 obserwacji z 30 państw w latach 2020–2025.

| Zmienna | Współczynnik (β) | Błąd standardowy | z | p-value |
|---|---:|---:|---:|---:|
| Stała | -5,6553 | 0,4409 | -12,8271 | 1,16e-37 |
| PKB per capita PPS | 3,7792e-05 | 8,3568e-06 | 4,5223 | 6,12e-06 |
| Log(1 + punkty ładowania na 100 tys. mieszkańców) | 0,5062 | 0,0703 | 7,2043 | 5,83e-13 |

Dopasowanie obejmuje 171 obserwacji z 30 państw i osiąga R² = 0,9399 w próbie estymacyjnej. Błędy standardowe są odporne i klastrowane według państwa. Istotność statystyczna predyktorów nie oznacza sama w sobie związku przyczynowego.

Porównanie walidacyjne na identycznej próbie testowej (53 obserwacje z lat 2024–2025) wskazuje R² = 0,8196, MAE = 5,26 p.p. i RMSE = 7,58 p.p. dla wariantu bez kosztu oraz odpowiednio 0,8053, 5,44 p.p. i 7,88 p.p. dla wariantu z kosztem. Oba warianty trenowano na tych samych 101 obserwacjach. Współczynnik relacji kosztu w tym modelu ma p = 0,3507. Na pełnej próbie bez kosztu (113 obserwacji treningowych, 58 testowych) uzyskano R² testowe = 0,7818, MAE = 6,66 p.p. i RMSE = 10,25 p.p.; wynik ten opisuje odrębny podział próby i nie powinien być porównywany wprost z walidacją wspólnej próby.

### 4.3 Konstrukcja scenariuszy wejściowych

Scenariusze różnią się dwiema ścieżkami wejściowymi:

| Scenariusz | Okno trendu PKB | Mnożnik przyrostu ładowarek |
|---|---|---:|
| Ostrożny | 2008–2025 | 0,75 |
| Bazowy | 2015–2025 | 1,00 |
| Przyspieszony | 2020–2025 | 1,25 |

Każda ścieżka PKB jest zakotwiczona w polskiej wartości z 2025 r. (33 816,5 PPS na mieszkańca). Infrastruktura opiera się na krzywej logistycznej dopasowanej do danych Polski z lat 2020–2025, zakotwiczonej w gęstości około 39,8 punktu na 100 tys. mieszkańców w 2025 r. Mnożnik dotyczy przyszłego przyrostu ponad poziom z 2025 r., a nie całego poziomu infrastruktury.

Mnożniki 0,75 i 1,25 są założeniem własnym (±25% od dopasowanej krzywej). Przy bazowej ścieżce PKB udział EV w 2040 r. wynosi wtedy 35,6–40,6%, wobec 38,4% w scenariuszu bazowym. W 2030 r. scenariusze odpowiadają około 50, 62 i 74 tys. publicznych punktów ładowania, czyli 57–85% celu z Krajowych ram polityki (86 949); cel na 2025 r. (23 670) zrealizowano w około 61%. Floty EV w 2040 r. (3,00–4,13 mln) są zbliżone do wartości z KPEiK (3,01–4,26 mln). Nie jest to niezależna walidacja, a porównanie punktów ładowania jest przybliżone ze względu na możliwe różnice w sposobie ich liczenia i inny zakres pojazdów.

Przyjęte warianty są scenariuszami trendowymi opartymi na ścieżkach PKB i ładowarek, bez jawnego wymuszania zgodności z regulacjami UE. Cele redukcji emisji nowych pojazdów, określone m.in. w [rozporządzeniu (UE) 2023/851](https://eur-lex.europa.eu/eli/reg/2023/851/oj/eng), odnoszą się do średnich emisji CO₂ flot producentów. Nie wyznaczają wprost udziału BEV+PHEV w polskich rejestracjach, dlatego nie zostały przeliczone na arbitralny próg udziału EV. Elastyczność rozliczania lat 2025–2027 wprowadzona [rozporządzeniem (UE) 2025/1214](https://eur-lex.europa.eu/eli/reg/2025/1214/oj/eng) również nie stanowi ścieżki udziału EV do 2040 r. Status regulacji po przeglądzie przewidzianym na 2026 r. należy zweryfikować przed złożeniem pracy.
Rzeczywisty udział EV w 2025 r. (12,96%) jest wspólnym punktem odniesienia na wykresie i w tabeli, ale nie przesuwa predykcji regresji. Prognoza modelowa rozpoczyna się w 2026 r.; dlatego pierwszy rok może być niższy od ostatniej obserwacji. Zachowano wynik równania bez dodatkowej korekty reszty.

| Rok | Ostrożny | Bazowy | Przyspieszony |
|---|---:|---:|---:|
| 2025 (obserwacja) | 12,96% | 12,96% | 12,96% |
| 2026 | 11,9% | 12,5% | 13,1% |
| 2030 | 20,1% | 23,2% | 26,4% |
| 2035 | 26,3% | 31,7% | 37,7% |
| 2040 | 30,8% | 38,4% | 46,8% |

W 2040 r. ścieżki wejściowe osiągają odpowiednio: PKB 49 942 / 55 728 / 62 390 PPS na mieszkańca oraz 189 / 238 / 288 punktów ładowania na 100 tys. mieszkańców. Są to scenariusze wrażliwości, a nie prognozy probabilistyczne. Pliki wynikowe: [tabela scenariuszy](wyniki/wyniki_modelu/prognoza_scenariusze_wejsciowe_ev_2026_2040.csv), [wykres udziału EV](wyniki/wykresy/scenariusze_wejsciowe_ev_2020_2040.png) i [wykres ścieżek wejściowych](wyniki/wykresy/sciezki_wejsciowe_scenariuszy_ev_2020_2040.png).

Prognozowanych udziałów BEV+PHEV nie należy interpretować jako ścieżki zgodnej z celami regulacyjnymi ani jako najbardziej prawdopodobnego wariantu rynku. Są to wyniki warunkowe względem historycznych zależności i przyjętych trendów wejściowych; nie modelują bezpośrednio reakcji rynku ani producentów na regulacje.

W dodatkowym teście kroczącym dla Polski (próba wspólna, model bez relacji kosztu; `test_kroczacy_polska.csv`) porównano trzy jednoroczne prognozy (2023–2025). Wariant bez korekty reszty uzyskał MAE 2,22 p.p. i RMSE 2,62 p.p., a wariant z korektą odpowiednio 3,06 p.p. i 3,60 p.p. Ze względu na małą liczbę testowanych prognoz wynik ma charakter diagnostyczny, nie rozstrzygający; nie stanowi dowodu, że korekta zawsze pogarsza prognozy.

### 4.4 Zakres prognozy i ograniczenia

Prognozę liczby EV wyznaczono przez połączenie nowych scenariuszy udziału EV z prognozą całkowitych nowych rejestracji. Stan floty GUS za 2025 r. wynosi 24 356 010 samochodów osobowych (za 2024 r., po korekcie CEPiK: 22 951 213) i jest wspólnym punktem bazowym całkowitej floty; w 2040 r. prognoza osiąga 35 874 202 samochody.

| Rok | Całkowita flota samochodów osobowych |
|---|---:|
| 2025 (GUS) | 24,36 mln |
| 2030 | 27,51 mln |
| 2035 | 31,35 mln |
| 2040 | 35,87 mln |

Punktem początkowym dla liczby EV jest obserwowany stan z 2025 r.: 235 300 pojazdów. Nowe EV w każdym kolejnym roku obliczono jako prognozowany udział EV w rejestracjach pomnożony przez prognozę wszystkich nowych rejestracji. Wyniki kumulowano bez odejmowania pojazdów wycofywanych z eksploatacji.

| Scenariusz | EV 2030 | Energia 2030 | EV 2035 | Energia 2035 | EV 2040 | Energia 2040 |
|---|---:|---:|---:|---:|---:|---:|
| Ostrożny | 0,748 mln | 2,22 TWh | 1,679 mln | 4,99 TWh | 2,996 mln | 8,90 TWh |
| Bazowy | 0,808 mln | 2,40 TWh | 1,913 mln | 5,68 TWh | 3,535 mln | 10,50 TWh |
| Przyspieszony | 0,870 mln | 2,58 TWh | 2,164 mln | 6,43 TWh | 4,125 mln | 12,25 TWh |

Zużycie energii oznacza szacowane zapotrzebowanie roczne przy założeniu 15 tys. km przebiegu, 18 kWh/100 km i 10% strat ładowania, czyli 2 970 kWh rocznie na EV. Nie jest to skumulowana energia zużyta w całym okresie prognozy.

Pliki wynikowe: [połączona tabela floty, liczby EV i energii](wyniki/wyniki_modelu/prognoza_scenariusze_wejsciowe_flota_energia_ev_2025_2040.csv) oraz [wykres floty i energii](wyniki/wykresy/prognoza_scenariusze_wejsciowe_flota_energia_ev_2024_2040.png).

### 4.4.1 Odtwarzalność wyników

Końcowe wyniki można odtworzyć z trzech głównych skryptów. Najpierw skrypt `prognozuj_scenariusze_wejsciowe_ev.py` estymuje model udziału EV na panelu rozszerzonym bez wymagania kompletności relacji kosztu i zapisuje tabelę trzech scenariuszy. Następnie `prognozuj_calkowita_flote_samochodow.py` wykorzystuje dane GUS oraz panel rejestracji samochodów do wyznaczenia całkowitej floty i liczby nowych rejestracji. Na końcu `polacz_scenariusze_wejsciowe_flota_energia.py` łączy oba wyniki z obserwowaną liczbą EV w 2025 r. i założeniami energetycznymi.

W analizie wykorzystano następujące główne pliki wynikowe: tabelę udziału EV `prognoza_scenariusze_wejsciowe_ev_2026_2040.csv`, tabelę całkowitej floty `prognoza_calkowitej_flota_samochodow_2025_2040.csv` oraz tabelę floty EV i energii `prognoza_scenariusze_wejsciowe_flota_energia_ev_2025_2040.csv`. Modele z relacją kosztu, walidacja historyczna oraz test odporności pełnią funkcję porównawczą i kontrolną; nie są podstawą końcowej ścieżki scenariuszowej.

Warianty wejściowe są deterministycznymi założeniami analizy wrażliwości. Nie obejmują przedziałów predykcji ani oszacowanych prawdopodobieństw. Model panelowy kontroluje stałe różnice między państwami, lecz nie identyfikuje samodzielnie efektów przyczynowych. Relacja kosztu była testowana, ale w modelu rozszerzonym jej współczynnik nie był istotny statystycznie; pominięcie jej w scenariuszowym równaniu należy traktować jako decyzję specyfikacyjną, a nie dowód braku znaczenia kosztów. Flota całkowita jest ekstrapolowana bez modelowania wycofań aut, a liczba EV we flocie jest kumulowana bez odejmowania wycofań EV; wyniki długookresowe należy interpretować jako uproszczone projekcje warunkowe.

Liczba nowych rejestracji jest ekstrapolowana liniowo z lat 2020–2024 (547 tys. w 2025 r., 961 tys. w 2040 r.), co przy braku wycofań daje flotę całkowitą odpowiadającą ok. 983 samochodom na 1000 mieszkańców w 2040 r. (667 w 2025 r., 629 w 2024 r., przy ludności z 2025 r.). Założenie to zawyża również flotę EV: przy stałych rejestracjach na poziomie 2025 r. wynosiłaby ona w 2040 r. 2,13 / 2,49 / 2,88 mln (ostrożny / bazowy / przyspieszony) zamiast 3,00 / 3,53 / 4,13 mln, a roczna energia 6,3 / 7,4 / 8,5 TWh zamiast 8,9 / 10,5 / 12,3 TWh (`wrazliwosc_floty_ev_na_rejestracje.csv`).

Wartości R² obu modeli nie stanowią bezpośrednio porównywalnego testu przewagi jednego wariantu, ponieważ modele oszacowano na różnych okresach i liczbach obserwacji. Do porównania predykcyjnego służą wyniki walidacji historycznej, w której oba warianty oceniono na wydzielonych obserwacjach z lat 2024–2025.

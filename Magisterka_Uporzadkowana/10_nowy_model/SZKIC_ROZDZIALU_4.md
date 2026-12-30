# Szkic Rozdziału 4

## Opracowanie modelu prognostycznego dotyczacego liczby pojazdow EV w Polsce z uwzglednieniem uwarunkowan ekonomicznych i infrastruktury ladowania

> Plik roboczy do pisania rozdzialu. Tekst w nawiasach kwadratowych nalezy uzupelnic lub usunac przed zlozeniem pracy.

---

## 4.1. Cel i zakres badania

### 4.1.1. Cel rozdzialu
- Wyjasnic, jaki problem prognostyczny rozwiazano.
- Okreslic, ze celem jest oszacowanie udzialu EV w nowych rejestracjach, liczby EV we flocie oraz zapotrzebowania na energie do 2040 r.
- Zdefiniowac EV jako laczna kategorie BEV i PHEV.

**Zdanie przewodnie:**
> Celem rozdzialu jest opracowanie warunkowego modelu scenariuszowego, ktory pozwala oszacowac rozwoj elektromobilnosci w Polsce na podstawie historycznych zaleznosci miedzy adopcja EV, poziomem PKB i infrastruktura ladowania.

### 4.1.2. Zakres przestrzenny i czasowy
- Panel panstw europejskich.
- Dane historyczne: glownie lata 2020-2025 dla modelu z ladowarkami.
- Prognoza: lata 2026-2040.
- Polska jako kraj, dla ktorego przygotowano scenariusze.

### 4.1.3. Charakter prognozy
- Scenariusze sa trendowa analiza wrazliwosci.
- Nie sa prognoza probabilistyczna.
- Nie sa bezposrednia prognoza zgodnosci z celami regulacyjnymi UE.
- Regulacje UE sa opisane jako kontekst, ale nie zostaly mechanicznie zamienione na udzial BEV+PHEV.

---

## 4.2. Dane i przygotowanie zbioru analitycznego

### 4.2.1. Zrodla danych
Opisac krotko:
- AF Observatory i dane rejestracyjne BEV/PHEV.
- Eurostat lub panel PKB per capita PPS.
- Dane o publicznych punktach ladowania.
- GUS jako zrodlo calkowitej floty samochodow osobowych.
- Dane cen energii i paliw jako zmienna testowana porownawczo.

**Tabela do wstawienia:** zrodlo, zmienna, okres, jednostka, zastosowanie.

### 4.2.2. Zmienne wykorzystane w modelu

| Zmienna | Rola | Jednostka / transformacja |
|---|---|---|
| Udzial BEV+PHEV w nowych rejestracjach | Zmienna zalezna | procent, nastepnie logit |
| PKB per capita PPS | Predyktor ekonomiczny | poziom liniowy |
| Punkty ladowania | Predyktor infrastrukturalny | punkty na 100 tys. mieszkancow, nastepnie ln(1+L) |
| Panstwo | Efekt staly | zmienne zero-jedynkowe |
| Relacja kosztu EV do benzyny | Predyktor porownawczy | uzyty tylko w wariantach kontrolnych |

### 4.2.3. Czyszczenie i laczenie danych
Opisac:
- ujednolicenie nazw panstw,
- sprawdzenie jednostek,
- sortowanie wedlug panstwa i roku,
- usuwanie obserwacji niekompletnych dla konkretnej specyfikacji,
- kontrole zakresow: udzial 0-100%, PKB dodatnie, ladowarki nieujemne.

### 4.2.4. Liczebnosc prob
Wstawic aktualne wartosci:
- model podstawowy: 431 obserwacji, 28 panstw,
- model z kosztem i ladowarkami: 154 obserwacje, 27 panstw,
- model scenariuszowy bez kosztu: 171 obserwacji, 30 panstw,
- okres modelu scenariuszowego: 2020-2025.

**Wazne:** Wyjasnic, ze liczebnosc zalezy od listy wymaganych zmiennych.

---

## 4.3. Konstrukcja modelu ekonometrycznego

### 4.3.1. Zmienna zalezna i transformacja logitowa
Wyjasnic, dlaczego udzial procentowy przeksztalcono do skali logitowej:

$$
logit(p)=ln\\left(\\frac{p}{1-p}\\right),
\\qquad p=\\frac{EV\\%}{100}.
$$

Dodac informacje o ograniczeniu wartosci do przedzialu $[10^{-6},1-10^{-6}]$ oraz o odwrotnej transformacji sigmoid.

### 4.3.2. Efekty stale panstw
Wyjasnic, ze zmienne zero-jedynkowe dla panstw kontroluja trwale roznice miedzy krajami, np.:
- strukture rynku,
- preferencje konsumentow,
- uwarunkowania instytucjonalne,
- roznice rozwojowe nieujete wprost w modelu.

### 4.3.3. Specyfikacje modeli
Opisac trzy warianty:

1. **Model podstawowy:** PKB + relacja kosztu.
2. **Model rozszerzony:** PKB + relacja kosztu + ladowarki.
3. **Model scenariuszowy:** PKB + ladowarki, bez relacji kosztu.

Model scenariuszowy:

$$
logit(EV_{it})=\\beta_0+\\beta_1 PKB_{it}+\\beta_2 ln(1+L_{it})+\\alpha_i+\\varepsilon_{it}.
$$

### 4.3.4. Estymacja
Opisac:
- OLS na zmiennej zaleznej w skali logitowej,
- efekty stale panstw,
- bledy standardowe odporne i klastrowane wedlug panstwa w dopasowaniu koncowym,
- interpretacje wspolczynnikow jako zaleznosci warunkowych, a nie efekty przyczynowe.

---

## 4.4. Wybor modelu koncowego i walidacja

### 4.4.1. Porownanie wariantow
Wyjasnic, ze relacja kosztu zostala sprawdzona, ale nie weszla do koncowej prognozy.

**Tabela do wstawienia:**
- wariant,
- liczba obserwacji,
- R² treningowe,
- R² testowe,
- MAE,
- RMSE.

Aktualne najwazniejsze wyniki na wspolnej probie:
- z kosztem: R² test = 0,8053; MAE = 5,44 p.p.; RMSE = 7,88 p.p.;
- bez kosztu: R² test = 0,8196; MAE = 5,26 p.p.; RMSE = 7,58 p.p.;
- p-value relacji kosztu: 0,3507.

### 4.4.2. Walidacja historyczna
Opisac podzial:
- trening: 2020-2023,
- test: 2024-2025.

Podkreslic, ze jest to ograniczona walidacja czasowa, a test obejmuje tylko dwa lata.

### 4.4.3. Test odpornosci
Opisac usuwanie wybranych krajow o wysokiej adopcji EV jako kontrole wplywu liderow rynku. **Uwaga:** plik `test_odpornosc_modelu_ev.csv` dotyczy modelu z relacja kosztu, w ktorego probie nie ma Norwegii, wiec wiersz `bez_Norwegia` jest identyczny z pelna proba i nic nie testuje. Do rozdzialu uzyc `test_odpornosc_modelu_scenariuszowego.csv` (skrypt `kontrole_odpornosci_i_wrazliwosci.py`), ktory wylacza kolejno liderow z probe wybranego modelu scenariuszowego.

Wynik (udzial EV w 2040 r.; ostrozny / bazowy / przyspieszony):
- pelna proba: 30,8% / 38,4% / 46,8%; wspolczynnik przy ln(1+L) = 0,5062,
- bez Norwegii: 32,0% / 40,5% / 50,1%; wspolczynnik 0,4679 (najwiekszy wplyw),
- bez Holandii, Danii, Szwecji, Finlandii lub Luksemburga: zmiana prognozy 2040 o co najwyzej 0,7 p.p. wzgledem pelnej proby; wspolczynnik 0,50-0,51.

Wniosek:
- wspolczynnik infrastruktury pozostaje dodatni po usunieciu kazdego z lidera,
- najwiekszy wplyw ma Norwegia (prognoza rosnie o 1,2-3,3 p.p.),
- nie oznacza to pelnej odpornosci modelu na wszystkie zmiany prob.

### 4.4.4. Uzasadnienie wyboru modelu
Sformulowac wniosek:
> Do prognozy wybrano model bez relacji kosztu, poniewaz na identycznej probie uzyskal nieco lepsze wyniki testowe, a relacja kosztu nie byla istotna statystycznie. Wybor ten jest decyzja specyfikacyjna i nie oznacza, ze koszty nie maja znaczenia ekonomicznego.

---

## 4.5. Budowa scenariuszy trendowych

### 4.5.1. Zasada konstrukcji scenariuszy
Wyjasnic, ze model potrzebuje przyszlych wartosci PKB i liczby ladowarek. Zamiast dodawac arbitralny impuls regulacyjny, zbudowano trzy sciezki trendowe.

### 4.5.2. Sciezki PKB

| Scenariusz | Okres trendu | Nachylenie |
|---|---|---:|
| Ostrozny | 2008-2025 | 1 075,00 PPS/rok |
| Bazowy | 2015-2025 | 1 460,78 PPS/rok |
| Przyspieszony | 2020-2025 | 1 904,91 PPS/rok |

Wszystkie sciezki sa zakotwiczone w polskim PKB z 2025 r.:

$$PKB_{t,s}=PKB_{2025}+b_s(t-2025).$$

### 4.5.3. Sciezki infrastruktury
Opisac dopasowanie funkcji logistycznej do danych Polski z lat 2020-2025:

$$L^*(t)=\\frac{K}{1+exp[-r(t-t_0)]}.$$

Nastepnie opisac mnozniki przyszlego przyrostu:
- ostrozny: 0,75,
- bazowy: 1,00,
- przyspieszony: 1,25.

Uzasadnienie: mnozniki to zalozenie wlasne (+/-25%); porownac z Krajowymi ramami (punkty ladowania 2030) i KPEiK (flota 2040), zaznaczajac, ze to nie jest niezalezna walidacja.

### 4.5.4. Brak osobnego scenariusza regulacyjnego
Wyjasnic:
- cele UE dotycza srednich emisji CO2 nowych pojazdow we flotach producentow,
- nie sa bezposrednim celem udzialu BEV+PHEV w Polsce,
- PHEV nie sa tym samym co pojazdy zeroemisyjne z rury wydechowej,
- dlatego regulacji nie przeliczono mechanicznie na prog 100% EV.

### 4.5.5. Wyniki scenariuszy udzialu EV
**Tabela do wstawienia:**

| Rok | Ostrozny | Bazowy | Przyspieszony |
|---|---:|---:|---:|
| 2025 | 12,96% obserwacja | 12,96% obserwacja | 12,96% obserwacja |
| 2030 | 20,1% | 23,2% | 26,4% |
| 2035 | 26,3% | 31,7% | 37,7% |
| 2040 | 30,8% | 38,4% | 46,8% |

---

## 4.6. Przeliczenie udzialu EV na liczbe pojazdow

### 4.6.1. Prognoza calkowitej floty samochodow
Opisac:
- kotwice GUS dla 2024 i 2025 r. (flota po korekcie CEPiK; 2025: 24 356 010),
- trend nowych rejestracji,
- kumulacje bez odejmowania wycofan.

$$
F_t=F_{t-1}+R_t.
$$

**Tabela:** calkowita flota w 2025, 2030, 2035 i 2040 r.

### 4.6.2. Prognoza liczby EV we flocie

$$
N^{new}_{EV,t,s}=R_t\\cdot\\frac{p_{t,s}}{100},
$$

$$
N_{EV,t,s}=N_{EV,t-1,s}+N^{new}_{EV,t,s}.
$$

Podkreslic, ze punktem startowym jest 235 300 EV w 2025 r.

### 4.6.3. Wyniki dla floty EV

| Scenariusz | EV 2030 | EV 2035 | EV 2040 |
|---|---:|---:|---:|
| Ostrozny | 0,748 mln | 1,679 mln | 2,996 mln |
| Bazowy | 0,808 mln | 1,913 mln | 3,535 mln |
| Przyspieszony | 0,870 mln | 2,164 mln | 4,125 mln |

### 4.6.4. Ograniczenie dotyczace wycofan i zalozenia o rejestracjach
Jasno napisac, ze:
- model nie odejmuje samochodow wycofanych z eksploatacji,
- dotyczy to floty calkowitej i floty EV,
- wyniki do 2040 r. sa uproszczona projekcja i moga byc zawyzone,
- nowe rejestracje to liniowy trend z lat 2020-2024: rosna z 547 tys. (2025) do 961 tys. (2040), a flota calkowita 35,9 mln to ok. 983 aut na 1000 mieszkancow (2025: 667, 2024: 629 przy tej samej ludnosci); to gorne oszacowanie,
- przy stalych rejestracjach na poziomie 2025 r. flota EV w 2040 r. wynosi 2,13 / 2,49 / 2,88 mln (zamiast 3,00 / 3,53 / 4,13 mln), a energia 6,3 / 7,4 / 8,5 TWh (zamiast 8,9 / 10,5 / 12,3 TWh); zrodlo: `wrazliwosc_floty_ev_na_rejestracje.csv`.

---

## 4.7. Szacunek zapotrzebowania na energie

### 4.7.1. Zalozenia energetyczne
- przebieg: 15 000 km rocznie,
- zuzycie: 18 kWh/100 km,
- straty ladowania: 10%,
- wynik: 2 970 kWh rocznie na EV.

### 4.7.2. Sposob obliczenia

$$
E_{t,s}=\\frac{N_{EV,t,s}\\cdot2\\,970}{10^9}\\text{ TWh/rok}.
$$

### 4.7.3. Wyniki energetyczne

| Scenariusz | Energia 2030 | Energia 2035 | Energia 2040 |
|---|---:|---:|---:|
| Ostrozny | 2,22 TWh | 4,99 TWh | 8,90 TWh |
| Bazowy | 2,40 TWh | 5,68 TWh | 10,50 TWh |
| Przyspieszony | 2,58 TWh | 6,43 TWh | 12,25 TWh |

### 4.7.4. Ograniczenie interpretacyjne
Wyjasnic, ze jedno zuzycie jednostkowe zastosowano wspolnie do BEV i PHEV. Rzeczywiste zuzycie energii przez PHEV moze byc nizsze i zalezy od udzialu jazdy w trybie elektrycznym.

---

## 4.8. Podsumowanie i ograniczenia modelu

### 4.8.1. Najwazniejsze wyniki
Podsumowac:
- wybrana specyfikacje,
- udzial EV w scenariuszach,
- liczbe EV we flocie,
- zapotrzebowanie energetyczne.

### 4.8.2. Ograniczenia
Wymienic:
1. ograniczona dlugosc szeregu danych o ladowarkach,
2. walidacja testowa obejmujaca lata 2024-2025,
3. brak modelowania wycofan pojazdow oraz liniowy trend nowych rejestracji (patrz 4.6.4),
4. laczne traktowanie BEV i PHEV,
5. brak jawnego modelowania regulacji UE,
6. brak przedzialow predykcji i prawdopodobienstw scenariuszy,
7. brak podstaw do interpretacji przyczynowej.

### 4.8.3. Wniosek koncowy
> Model jest narzedziem do warunkowej analizy rozwoju elektromobilnosci w Polsce. Jego wyniki pokazuja, jak zmienia sie liczba EV przy okreslonych zalozeniach dotyczacych rozwoju gospodarczego i infrastruktury ladowania; nie stanowia natomiast pewnej prognozy ani oceny zgodnosci rynku z regulacjami UE.

---

## Lista tabel i wykresow do rozdzialu

- Tabela 4.1. Zrodla danych i zmienne modelu.
- Tabela 4.2. Liczebnosc prob analitycznych.
- Tabela 4.3. Wyniki estymacji modeli.
- Tabela 4.4. Wyniki walidacji historycznej.
- Tabela 4.5. Parametry scenariuszy PKB i infrastruktury.
- Tabela 4.6. Prognozowany udzial EV w nowych rejestracjach.
- Tabela 4.7. Prognozowana calkowita flota samochodow.
- Tabela 4.8. Prognozowana liczba EV we flocie.
- Tabela 4.9. Prognozowane zuzycie energii.
- Rysunek 4.1. Schemat przeplywu obliczen.
- Rysunek 4.2. Historyczny i prognozowany udzial EV.
- Rysunek 4.3. Sciezki PKB i liczby ladowarek.
- Rysunek 4.4. Calkowita flota samochodow.
- Rysunek 4.5. Liczba EV we flocie i zuzycie energii.

## Kolejnosc pisania

1. Napisz 4.1 i 4.2, korzystajac z metodologii i tabel zrodlowych.
2. Napisz 4.3, pokazujac rownania i specyfikacje modeli.
3. Napisz 4.4 jako uzasadnienie wyboru wariantu bez kosztu.
4. Napisz 4.5, opisujac konstrukcje trzech scenariuszy trendowych.
5. Napisz 4.6 i 4.7 na podstawie aktualnych tabel wynikowych.
6. Na koncu uzupelnij 4.8 o ograniczenia i wnioski.
7. Po wpisaniu danych liczbowych wykonaj kontrole zgodnosci z plikami CSV.

---

## Dodatek: gotowe akapity i zrodla tabel

Ponizsze fragmenty mozna wykorzystac jako baze tekstu. Przed zlozeniem pracy dostosuj je do stylu calej pracy i usun uwagi techniczne.

### Cel i charakter prognozy

> Celem opracowanego modelu jest oszacowanie rozwoju elektromobilnosci w Polsce do 2040 r. W pierwszym etapie prognozowany jest udzial pojazdow elektrycznych w nowych rejestracjach samochodow osobowych. Nastepnie udzial ten zostaje przeliczony na liczbe nowych pojazdow EV oraz skumulowany stan floty. W ostatnim etapie liczba pojazdow zostaje wykorzystana do oszacowania rocznego zapotrzebowania na energie elektryczna. W analizie pojazdy EV obejmuja lacznie samochody BEV i PHEV.

> Wyniki maja charakter warunkowej projekcji scenariuszowej. Sa zalezne od przyjetych sciezek PKB per capita oraz rozwoju infrastruktury ladowania. Scenariusze nie sa rozkladami prawdopodobienstwa i nie wskazuja jednego najbardziej prawdopodobnego wyniku. Nie nalezy ich rowniez interpretowac jako bezposredniej prognozy zgodnosci polskiego rynku z celami regulacyjnymi Unii Europejskiej.

### Dane i proby

> W badaniu wykorzystano panel danych panstw europejskich obejmujacy informacje o udziale BEV i PHEV w nowych rejestracjach, poziomie PKB per capita PPS oraz liczbie publicznych punktow ladowania. Dane dotyczace floty i rejestracji pojazdow uzupelniono o informacje o cenach energii i paliw. Do konstrukcji modulu dotyczacego calej floty samochodow osobowych wykorzystano dane GUS, natomiast obserwowany stan floty EV w Polsce w 2025 r. pochodzi z panelu samochodowego.

> Liczebnosc proby byla ustalana oddzielnie dla kazdej specyfikacji modelu. Model podstawowy obejmuje 431 obserwacji dla 28 panstw, model rozszerzony z relacja kosztu i ladowarkami 154 obserwacje dla 27 panstw, natomiast wybrany model scenariuszowy bez relacji kosztu 171 obserwacji dla 30 panstw. Roznica wynika z dostepnosci poszczegolnych zmiennych i nie oznacza bledu w laczeniu danych.

### Model i wybor wariantu koncowego

> Udzial pojazdow EV jest zmienna ograniczona do przedzialu od 0 do 100 procent. Aby zastosowac model liniowy i uniknac prognoz spoza tego przedzialu, udzial przeksztalcono do skali logitowej. Po estymacji wartosc prognozowana jest przeksztalcana funkcja sigmoid, a wynik raportowany jest ponownie jako procentowy udzial EV.

> Parametry oszacowano metoda najmniejszych kwadratow na zmiennej zaleznej w skali logitowej. W modelu uwzgledniono efekty stale panstw poprzez zestaw zmiennych zero-jedynkowych. W koncowym dopasowaniu zastosowano bledy standardowe odporne i klastrowane wedlug panstwa. Wspolczynniki nalezy interpretowac jako zaleznosci warunkowe w analizowanym panelu, a nie jako bezposrednie efekty przyczynowe.

> Relacja kosztu EV do samochodu benzynowego zostala sprawdzona w modelach porownawczych, lecz nie zostala wykorzystana jako predyktor w koncowej prognozie scenariuszowej. Na wspolnej probie wariant bez relacji kosztu uzyskal nieco lepsze wyniki testowe niz wariant z kosztem, a p-value wspolczynnika relacji kosztu wynioslo 0,3507. Wybor ten jest decyzja specyfikacyjna i nie oznacza, ze koszty nie maja znaczenia ekonomicznego.

### Scenariusze trendowe

> Dla Polski skonstruowano trzy scenariusze trendowe: ostrozny, bazowy i przyspieszony. Roznia sie one dlugoscia okna wykorzystanego do oszacowania trendu PKB oraz mnoznikiem przyszlego przyrostu liczby ladowarek. Wszystkie sciezki PKB sa zakotwiczone w obserwowanej wartosci z 2025 r., a sciezka infrastruktury jest oparta na funkcji logistycznej dopasowanej do polskich danych z lat 2020-2025. W ten sposob scenariusze odzwierciedlaja rozne tempa rozwoju czynnikow ekonomicznych i infrastrukturalnych, bez wprowadzania arbitralnego impulsu do rownania regresji.

> Regulacje Unii Europejskiej potraktowano jako kontekst interpretacyjny, a nie jako bezposredni predyktor modelu. Cele regulacyjne odnosza sie do srednich emisji CO2 nowych pojazdow we flotach producentow, natomiast zmienna modelowana w niniejszej pracy jest udzial BEV+PHEV w nowych rejestracjach w Polsce. Sa to rozne wielkosci, poniewaz PHEV nie sa rownoznaczne z pojazdami zeroemisyjnymi, a zgodnosc z regulacja jest oceniana na poziomie producenta.

### Flota i energia

> Liczbe EV we flocie wyznaczono poprzez polaczenie prognozowanego udzialu EV w nowych rejestracjach z prognoza lacznej liczby nowych rejestracji samochodow osobowych. Punktem poczatkowym jest obserwowany stan 235 300 pojazdow EV w 2025 r. W kazdym kolejnym roku liczba nowych EV jest obliczana jako iloczyn liczby wszystkich nowych rejestracji i prognozowanego udzialu EV. Nastepnie nowe pojazdy sa dodawane do stanu z poprzedniego roku.

> W podstawowym wariancie obliczeniowym nie modelowano wycofywania pojazdow z eksploatacji. Oznacza to, ze liczba EV jest kumulowana, a nie pomniejszana o pojazdy wycofane. To uproszczenie moze prowadzic do zawyzenia stanu floty w dlugim okresie. Wyniki nalezy traktowac jako projekcje warunkowe w wariancie bez wycofan.

> Roczne zapotrzebowanie na energie oszacowano na podstawie liczby pojazdow EV we flocie oraz stalego zuzycia jednostkowego. Przyjeto roczny przebieg 15 000 km, zuzycie 18 kWh na 100 km oraz 10-procentowe straty ladowania. Daje to 2 970 kWh rocznie na pojazd. Parametr zastosowano lacznie dla BEV i PHEV, dlatego wynik energetyczny nalezy traktowac jako przyblizenie.

### Ograniczenia

> Do najwazniejszych ograniczen analizy nalezy zaliczyc krotki okres dostepnosci porownywalnych danych o infrastrukturze ladowania, ograniczony okres walidacji testowej oraz brak modelowania wycofan pojazdow. Ponadto BEV i PHEV sa analizowane lacznie, mimo ze ich wplyw na zuzycie energii moze byc odmienny. Model nie uwzglednia regulacji UE jako osobnej sciezki prognostycznej i nie dostarcza przedzialow predykcji ani prawdopodobienstw scenariuszy. Z tego powodu wyniki nalezy interpretowac jako analize wrazliwosci, a nie jako pewna prognoze rynku.

## Mapa zrodel tabel i obrazow

| Tabela / rysunek | Z czego brac dane lub obraz |
|---|---|
| Tabela 4.1: zrodla danych i zmienne | Sekcja 1.1 tego pliku oraz [panel_analityczny_rozszerzony.csv](dane_przetworzone/panele_analityczne/panel_analityczny_rozszerzony.csv) |
| Tabela 4.2: liczebnosc prob | [panel_analityczny_podstawowy.csv](dane_przetworzone/panele_analityczne/panel_analityczny_podstawowy.csv) i [panel_analityczny_rozszerzony.csv](dane_przetworzone/panele_analityczne/panel_analityczny_rozszerzony.csv) |
| Tabela 4.3: wspolczynniki modeli | [statystyki_modelu_ev_z_ladowarkami_bez_relacji.csv](wyniki/wyniki_modelu/statystyki_modelu_ev_z_ladowarkami_bez_relacji.csv) i [statystyki_modelu_ev_z_ladowarkami.csv](wyniki/wyniki_modelu/statystyki_modelu_ev_z_ladowarkami.csv) |
| Tabela 4.4: walidacja | [walidacja_historyczna_modeli_ev.csv](wyniki/wyniki_modelu/walidacja_historyczna_modeli_ev.csv) oraz [porownanie_modeli_relacja_kosztu.csv](wyniki/wyniki_modelu/porownanie_modeli_relacja_kosztu.csv) |
| Tabela 4.5-4.6: scenariusze i udzial EV | [prognoza_scenariusze_wejsciowe_ev_2026_2040.csv](wyniki/wyniki_modelu/prognoza_scenariusze_wejsciowe_ev_2026_2040.csv) |
| Tabela 4.7: calkowita flota | [prognoza_calkowitej_flota_samochodow_2025_2040.csv](wyniki/wyniki_modelu/prognoza_calkowitej_flota_samochodow_2025_2040.csv) |
| Tabela 4.8-4.9: flota EV i energia | [prognoza_scenariusze_wejsciowe_flota_energia_ev_2025_2040.csv](wyniki/wyniki_modelu/prognoza_scenariusze_wejsciowe_flota_energia_ev_2025_2040.csv) |
| Rysunek 4.2: udzial EV | [scenariusze_wejsciowe_ev_2020_2040.png](wyniki/wykresy/scenariusze_wejsciowe_ev_2020_2040.png) |
| Rysunek 4.3: sciezki wejscia | [sciezki_wejsciowe_scenariuszy_ev_2020_2040.png](wyniki/wykresy/sciezki_wejsciowe_scenariuszy_ev_2020_2040.png) |
| Rysunek 4.4: calkowita flota | [prognoza_calkowitej_flota_samochodow_2025_2040.png](wyniki/wykresy/prognoza_calkowitej_flota_samochodow_2025_2040.png) |
| Rysunek 4.5: flota EV i energia | [prognoza_scenariusze_wejsciowe_flota_energia_ev_2024_2040.png](wyniki/wykresy/prognoza_scenariusze_wejsciowe_flota_energia_ev_2024_2040.png) |

**Podpis pod tabela:** `Zrodlo: opracowanie wlasne na podstawie [nazwa pliku CSV].`

**Podpis pod wykresem:** `Zrodlo: opracowanie wlasne na podstawie danych z [nazwa pliku CSV].`

Nie wklejaj do pracy zrzutow ekranu z Excela ani z terminala. Tabele przepisz lub sformatuj w edytorze tekstu na podstawie CSV, a wykresy wstaw z katalogu `wyniki/wykresy/`.

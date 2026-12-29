# 4.7 Zapotrzebowanie na energię elektryczną

Ostatnim krokiem obliczeń jest przeliczenie floty EV na roczne zapotrzebowanie na energię elektryczną pobieraną z sieci. Wynik jest orientacyjnym rzędem wielkości, a nie prognozą obciążenia systemu elektroenergetycznego: nie uwzględnia on rozkładu ładowania w ciągu doby ani mocy szczytowej.

## 4.7.1 Założenia przeliczenia

Roczne zapotrzebowanie obliczono, mnożąc liczbę EV we flocie przez średnie roczne zużycie energii jednego pojazdu:

$$E_t=\frac{N_t\cdot e}{10^{9}},\qquad e=\frac{d}{100}\cdot c\cdot(1+s),$$

gdzie:\
$E_t$ – roczne zapotrzebowanie floty EV na energię elektryczną w roku $t$ (TWh),\
$N_t$ – liczba EV (BEV i PHEV) we flocie w roku $t$ (sekcja 4.6),\
$e$ – roczne zużycie energii jednego pojazdu z uwzględnieniem strat ładowania (kWh na pojazd rocznie),\
$d$ – średni roczny przebieg pojazdu (km),\
$c$ – zużycie energii przez pojazd (kWh na 100 km),\
$s$ – straty energii podczas ładowania (ułamek energii pobranej przez pojazd),\
$10^{9}$ – przelicznik kWh na TWh.

Przyjęto przebieg $d$ = 15 000 km rocznie,[^11] zużycie $c$ = 18 kWh/100 km[^12] i straty ładowania $s$ = 10%.[^13] Daje to

$$e=\frac{15\,000}{100}\cdot 18\cdot 1{,}10=2\,970\ \text{kWh na pojazd rocznie}.$$

Bez strat ładowania zużycie wynosiłoby 2 700 kWh. Wszystkie parametry są stałe w czasie i takie same dla każdego scenariusza, więc różnice między scenariuszami wynikają wyłącznie z liczby pojazdów. Wartość $E_t$ oznacza energię zużywaną w danym roku, a nie sumę za cały okres. Ponieważ $E_t$ zależy od $N_t$ proporcjonalnie, zmiana dowolnego z parametrów $d$, $c$ lub $s$ o dany procent zmienia wynik o ten sam procent.

**Tabela 4.12.** Założenia przeliczenia floty EV na zapotrzebowanie na energię

| Parametr | Wartość | Jednostka |
|---|---:|---|
| Średni roczny przebieg $d$ | 15 000 | km na pojazd rocznie |
| Zużycie energii $c$ | 18 | kWh/100 km |
| Straty ładowania $s$ | 10 | % |
| Roczne zużycie na pojazd $e$ | 2 970 | kWh na pojazd rocznie |

Źródło: założenia własne; uzasadnienie w przypisach 11–13.

Parametry te są jednakowe dla BEV i PHEV, ponieważ model prognozuje łączną liczbę EV. Jest to uproszczenie, które zawyża wynik. PHEV pobiera energię z sieci tylko w trybie elektrycznym, a w pozostałej części jazdy korzysta ze spalinowego, więc jego zużycie energii elektrycznej jest niższe niż pojazdu w pełni elektrycznego. W 2025 r. do PHEV należało 49,6% floty EV (116 607 z 235 300 pojazdów), a w nowych rejestracjach EV 44,1% (34 137 z 77 448). Struktury BEV i PHEV w przyszłości nie prognozowano, więc ich udziału nie można uwzględnić w obliczeniach. Wynik należy czytać jako górne oszacowanie z tego tytułu.

## 4.7.2 Wyniki

**Tabela 4.13.** Roczne zapotrzebowanie floty EV na energię elektryczną (TWh)

| Rok | Ostrożny | Bazowy | Przyspieszony |
|---|---:|---:|---:|
| 2025 | 0,70 | 0,70 | 0,70 |
| 2030 | 2,22 | 2,40 | 2,58 |
| 2035 | 4,99 | 5,68 | 6,43 |
| 2040 | 8,90 | 10,50 | 12,25 |

Źródło: obliczenia własne. Wartość z 2025 r. dotyczy floty obserwowanej (235 300 EV).

![](../rysunki/Rys_4_8_energia_ev.png)

**Rysunek 4.8.** Roczne zapotrzebowanie floty EV na energię elektryczną w scenariuszach. Źródło: obliczenia własne.

W scenariuszu bazowym zapotrzebowanie rośnie z 0,70 TWh w 2025 r. do 2,40 TWh w 2030 r. i 10,50 TWh w 2040 r., czyli około 15-krotnie, tak samo jak flota EV. W 2040 r. rozpiętość między scenariuszami wynosi 3,4 TWh (od 8,90 do 12,25 TWh). Roczny przyrost zapotrzebowania na koniec okresu to około 0,9–1,3 TWh w zależności od scenariusza.

[WKLEJ: porównanie z krajowym zużyciem energii elektrycznej brutto (rok, wartość, źródło), jeśli ma być użyte w pracy; wynik 10,5 TWh w 2040 r. warto wtedy odnieść do tej wartości, zaznaczając, że nie jest to prognoza całkowitego popytu na energię.]

## 4.7.3 Ograniczenia i wrażliwość

Zapotrzebowanie obliczono dla liczby pojazdów na koniec roku, a nie dla średniej floty w ciągu roku. Samochody dodane w danym roku jeździły krócej niż przez cały rok, więc wynik jest nieco zawyżony. Zastosowanie średniej z floty na początku i na końcu roku obniżyłoby wartość dla 2040 r. o około 5% (do 8,5 / 10,0 / 11,6 TWh w scenariuszach: ostrożnym, bazowym i przyspieszonym). Pozostałe uproszczenia są następujące: stałe parametry jazdy i zużycia w całym okresie, jednakowy przebieg pojazdów niezależnie od wieku oraz brak podziału na BEV i PHEV (sekcja 4.7.1).

Wynik zależy też od założeń z sekcji 4.6, ponieważ jest proporcjonalny do floty EV. Tabela 4.14 pokazuje zapotrzebowanie w 2040 r. przy trzech założeniach o liczbie rejestracji.

**Tabela 4.14.** Wrażliwość rocznego zapotrzebowania na energię w 2040 r. na założenie o liczbie rejestracji (TWh)

| Scenariusz | Trend liniowy (model) | Stałe rejestracje 547 tys. | Stałe rejestracje 598 tys. (EAFO 2025) |
|---|---:|---:|---:|
| Ostrożny | 8,9 | 6,3 | 6,8 |
| Bazowy | 10,5 | 7,4 | 8,0 |
| Przyspieszony | 12,3 | 8,5 | 9,3 |

Źródło: obliczenia własne.

Przy stałych rejestracjach zapotrzebowanie w 2040 r. jest o 23–30% niższe niż przy trendzie liniowym, tak samo jak flota EV. Dla scenariusza bazowego wynik mieści się więc w przedziale około 7,4–10,5 TWh rocznie. Wraz z ograniczeniami z sekcji 4.7.1 i uproszczeniem dotyczącym PHEV oznacza to, że 10,5 TWh jest najwyższą z rozważanych wartości dla scenariusza bazowego.

[^11]: [WKLEJ ŹRÓDŁO: średni roczny przebieg samochodu osobowego w Polsce lub w UE – uzasadnienie wartości 15 000 km]

[^12]: [WKLEJ ŹRÓDŁO: typowe zużycie energii przez samochód elektryczny, kWh/100 km – uzasadnienie wartości 18 kWh/100 km]

[^13]: [WKLEJ ŹRÓDŁO: sprawność ładowania / straty energii podczas ładowania – uzasadnienie wartości 10%]

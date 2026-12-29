# 4.6 Przeliczenie udziału EV na liczbę pojazdów

Udział EV w nowych rejestracjach (sekcja 4.5) nie mówi jeszcze, ile samochodów elektrycznych będzie jeździć po polskich drogach. Aby to oszacować, potrzebna jest liczba nowych rejestracji w kolejnych latach oraz stan wyjściowy floty. Obliczenia wykonano najpierw dla floty całkowitej, a następnie dla floty EV.

## 4.6.1 Prognoza floty całkowitej

Flotę całkowitą samochodów osobowych prognozuje się, dodając do jej stanu z poprzedniego roku liczbę nowych rejestracji:

$$F_t=F_{t-1}+R_t,$$

gdzie:\
$F_t$ – liczba samochodów osobowych w Polsce w roku $t$,\
$F_{t-1}$ – liczba samochodów osobowych w roku poprzednim,\
$R_t$ – liczba nowych rejestracji samochodów osobowych w roku $t$.

Punktem wyjścia jest flota z końca 2024 r., już po korekcie rejestru CEPiK (22 951 213 samochodów, sekcja 4.2). Liczbę nowych rejestracji w latach 2020–2024 oszacowano jako liczbę nowych rejestracji EV podzieloną przez ich udział w nowych rejestracjach (obie wielkości pochodzą z EAFO). Otrzymano wartości od 419 do 552 tys. rocznie (427, 448, 419, 475 i 552 tys.). Do tych pięciu wartości dopasowano prostą metodą najmniejszych kwadratów i przedłużono ją do 2040 r. Nachylenie trendu wynosi około 27,6 tys. rejestracji na rok, co daje 547 tys. w 2025 r. i 961 tys. w 2040 r. Tak wyznaczone $R_t$ jest wspólne dla wszystkich scenariuszy.

**Tabela 4.9.** Prognoza floty całkowitej samochodów osobowych w Polsce

| Rok | Nowe rejestracje $R_t$ (tys.) | Flota całkowita $F_t$ (mln) |
|---|---:|---:|
| 2024 (GUS) | – | 22,95 |
| 2025 | 547 | 23,50 |
| 2030 | 685 | 26,65 |
| 2035 | 823 | 30,49 |
| 2040 | 961 | 35,02 |

Źródło: obliczenia własne na podstawie danych GUS i EAFO. Wartości od 2025 r. są prognozą.

![](../rysunki/Rys_4_6_flota_calkowita.png)

**Rysunek 4.6.** Flota samochodów osobowych w Polsce: dane GUS i prognoza do 2040 r. Źródło: obliczenia własne na podstawie danych GUS.

Prognozowana flota rośnie w latach 2024–2040 średnio o około 0,75 mln samochodów rocznie, czyli w podobnym tempie jak w latach 2018–2023 według GUS (0,76 mln rocznie). Tempo to jest jednak utrzymane przy rosnącej liczbie rejestracji i bez wycofywania pojazdów, co omówiono w sekcji 4.6.3.

## 4.6.2 Flota pojazdów EV

Liczbę nowych EV w danym roku otrzymuje się, mnożąc liczbę wszystkich nowych rejestracji przez prognozowany udział EV, a flotę EV – dodając je do stanu z roku poprzedniego:

$$N^{new}_t=R_t\cdot\frac{p_t}{100},\qquad N_t=N_{t-1}+N^{new}_t,$$

gdzie:\
$N^{new}_t$ – liczba nowych EV zarejestrowanych w roku $t$,\
$R_t$ – liczba nowych rejestracji samochodów osobowych w roku $t$ (sekcja 4.6.1),\
$p_t$ – prognozowany udział EV w nowych rejestracjach w roku $t$ w %, zależny od scenariusza (tabela 4.8),\
$N_t$ – liczba EV (BEV i PHEV) we flocie w roku $t$,\
$N_{t-1}$ – liczba EV we flocie w roku poprzednim.

Flota EV na koniec 2025 r. wynosi 235 300 pojazdów (EAFO, sekcja 4.2) i jest punktem wyjścia w każdym scenariuszu. Stanowi ona 1,0% floty całkowitej z tego roku.

**Tabela 4.10.** Prognozowana flota EV w Polsce (mln pojazdów; w nawiasie udział we flocie całkowitej)

| Rok | Ostrożny | Bazowy | Przyspieszony |
|---|---:|---:|---:|
| 2025 (obserwacja) | 0,235 (1,0%) | 0,235 (1,0%) | 0,235 (1,0%) |
| 2030 | 0,748 (2,8%) | 0,808 (3,0%) | 0,870 (3,3%) |
| 2035 | 1,679 (5,5%) | 1,913 (6,3%) | 2,164 (7,1%) |
| 2040 | 2,996 (8,6%) | 3,535 (10,1%) | 4,125 (11,8%) |

Źródło: obliczenia własne.

![](../rysunki/Rys_4_7_flota_ev.png)

**Rysunek 4.7.** Flota EV w Polsce: dane historyczne i scenariusze do 2040 r. Źródło: obliczenia własne na podstawie danych EAFO.

W scenariuszu bazowym flota EV rośnie z 0,24 mln w 2025 r. do 0,81 mln w 2030 r. i 3,53 mln w 2040 r., czyli około 15-krotnie. W 2040 r. EV stanowią przy tym około 10% floty, mimo że w nowych rejestracjach ich udział wynosi wtedy 38,4%. Różnica wynika z tego, że flota zmienia się powoli: nowe rejestracje to w jednym roku niewielka część wszystkich samochodów. Rozpiętość między scenariuszami w 2040 r. wynosi 1,13 mln pojazdów (od 3,00 do 4,13 mln).

## 4.6.3 Ograniczenia i wrażliwość na założenie o rejestracjach

Wyniki z sekcji 4.6.1 i 4.6.2 opierają się na trzech uproszczeniach: dwa z nich zawyżają wyniki, a jedno może je zaniżać.

Pierwszym uproszczeniem jest brak wycofań pojazdów: flota tylko rośnie o nowe rejestracje. Dla floty całkowitej jest to istotne, bo w rzeczywistości część samochodów jest wycofywana z ruchu. Dla floty EV skutek jest mniejszy, ponieważ jest to flota młoda: nowe rejestracje EV z lat 2020–2025 (185 tys.) odpowiadają za 79% stanu z 2025 r. Wpływ ten będzie jednak rósł wraz ze starzeniem się pojazdów w horyzoncie do 2040 r.

Drugim uproszczeniem jest pominięcie zmian w flocie niezwiązanych z rejestracjami nowych pojazdów. W latach 2019–2025 flota EV wzrosła o 228 tys. przy 185 tys. nowych rejestracji EV, czyli o 23% więcej. Różnicę mogą tłumaczyć m.in. rejestracje używanych pojazdów sprowadzonych z zagranicy, których model nie prognozuje. Działa to w przeciwnym kierunku niż pominięcie wycofań i może zaniżać prognozowaną flotę EV.

Trzecim uproszczeniem jest liniowy wzrost liczby nowych rejestracji, z 547 tys. w 2025 r. do 961 tys. w 2040 r., oparty na pięciu obserwacjach. Przy takim założeniu flota całkowita w 2040 r. wynosi 35,0 mln, czyli około 959 samochodów na 1000 mieszkańców, przy ludności z 1 stycznia 2025 r. (36,5 mln). W 2024 r., po korekcie rejestru, wskaźnik ten wynosił 629, więc prognoza oznacza wzrost o ponad połowę. Trend daje przy tym dla 2025 r. wartość o 8% niższą niż wynika z danych EAFO (547 tys. wobec 598 tys.), a do 2040 r. zakłada wzrost rejestracji o 76%, więc wynik silnie zależy od przyjętego kształtu trendu.

Aby ocenić wpływ tego założenia, obliczono flotę EV w 2040 r. przy stałej liczbie rejestracji: na poziomie trendu z 2025 r. (547 tys. rocznie) oraz na poziomie wynikającym z danych EAFO za 2025 r. (598 tys. rocznie). Przy stałych rejestracjach flota całkowita w 2040 r. wynosi 31,7 mln (około 869 samochodów na 1000 mieszkańców).

**Tabela 4.11.** Wrażliwość floty EV w 2040 r. na założenie o liczbie rejestracji (mln pojazdów)

| Scenariusz | Trend liniowy (model) | Stałe rejestracje 547 tys. | Stałe rejestracje 598 tys. (EAFO 2025) |
|---|---:|---:|---:|
| Ostrożny | 3,00 | 2,13 | 2,31 |
| Bazowy | 3,53 | 2,49 | 2,70 |
| Przyspieszony | 4,13 | 2,88 | 3,12 |

Źródło: obliczenia własne.

Zastąpienie trendu liniowego stałymi rejestracjami obniża flotę EV w 2040 r. o 29–30% przy poziomie 547 tys. i o 23–24% przy poziomie 598 tys. Wpływ tego założenia jest więc podobny do wpływu wyboru scenariusza: w scenariuszu bazowym zmiana założenia o rejestracjach zmienia wynik o 1,05 mln pojazdów (od 3,53 do 2,49 mln), a zmiana scenariusza przy trendzie liniowym o 1,13 mln (od 3,00 do 4,13 mln). Z tego powodu wynik dla scenariusza bazowego warto podawać jako przedział około 2,5–3,5 mln EV w 2040 r., a nie jako jedną wartość.

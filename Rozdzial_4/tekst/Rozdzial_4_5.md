# 4.5 Scenariusze trendowe

Prognozę udziału EV otrzymuje się, podstawiając do modelu scenariuszowego (sekcja 4.3) przyszłe wartości PKB per capita i liczby punktów ładowania w Polsce. Tych wartości nie znamy, dlatego przyjęto trzy scenariusze ich ścieżek: ostrożny, bazowy i przyspieszony. Nie są to prognozy o przypisanym prawdopodobieństwie, lecz zestawy założeń, które pokazują, jak wynik zmienia się przy wolniejszym i szybszym rozwoju. We wszystkich scenariuszach model, współczynniki i efekt stały Polski są takie same, a różnią się tylko ścieżki zmiennych objaśniających.

## 4.5.1 Założenia scenariuszy

PKB per capita rośnie w każdym scenariuszu liniowo, od wartości z 2025 r.:

$$PKB_{t,s}=PKB_{2025}+b_s\,(t-2025),$$

gdzie:\
$PKB_{t,s}$ – PKB per capita Polski w PPS w roku $t$ w scenariuszu $s$,\
$PKB_{2025}$ – PKB per capita Polski w 2025 r. (33 816,5 PPS), wspólny punkt wyjścia scenariuszy; jest to wartość wstępna,\
$b_s$ – roczny przyrost PKB w scenariuszu $s$ (PPS na rok),\
$t$ – rok prognozy.

Przyrost $b_s$ jest współczynnikiem kierunkowym prostej dopasowanej metodą najmniejszych kwadratów do PKB Polski w wybranym oknie lat. W scenariuszu ostrożnym okno obejmuje lata 2008–2025, w bazowym 2015–2025, a w przyspieszonym 2020–2025. Dłuższe okno uwzględnia więc także lata wolniejszego wzrostu, a krótsze tylko ostatnie, szybsze (tabela 4.7).

Liczbę punktów ładowania opisuje krzywa logistyczna, której wzrost jest najpierw szybki, a potem słabnie wraz z nasyceniem sieci:

$$L^{*}(t)=\frac{K}{1+e^{-r\,(t-t_0)}},$$

gdzie:\
$L^{*}(t)$ – dopasowana liczba punktów ładowania na 100 tys. mieszkańców w roku $t$,\
$K$ – poziom nasycenia, do którego dąży krzywa,\
$r$ – tempo wzrostu,\
$t_0$ – rok, w którym krzywa osiąga połowę poziomu nasycenia (punkt przegięcia).

Parametry dopasowano do danych dla Polski z lat 2020–2025 nieliniową metodą najmniejszych kwadratów i otrzymano $K\approx 238{,}9$, $r\approx 0{,}499$ i $t_0\approx 2028{,}2$. Poziom nasycenia pochodzi zatem z sześciu obserwacji z początku rozwoju sieci i należy go traktować jako założenie, a nie dobrze oszacowaną wielkość. Dla porównania, mediana liczby punktów ładowania w 29 państwach w 2025 r. wynosiła 119 na 100 tys. mieszkańców, a w Holandii 1 124. Scenariusze nie zmieniają więc samej krzywej, lecz skalują przyrost ponad poziom z 2025 r.:

$$L_{t,s}=L_{2025}+m_s\,\max\{L^{*}(t)-L^{*}(2025),\,0\},$$

gdzie:\
$L_{t,s}$ – liczba punktów ładowania na 100 tys. mieszkańców w roku $t$ w scenariuszu $s$,\
$L_{2025}$ – liczba punktów ładowania w Polsce w 2025 r. (39,79 na 100 tys. mieszkańców),\
$m_s$ – mnożnik przyrostu w scenariuszu $s$ (0,75; 1,00; 1,25),\
$L^{*}(2025)$ – wartość krzywej logistycznej w 2025 r.

Dzięki temu ścieżka każdego scenariusza zaczyna się od faktycznej wartości z 2025 r. Poziom nasycenia wynosi w nich około 189, 239 i 288 punktów na 100 tys. mieszkańców (odpowiednio w scenariuszu ostrożnym, bazowym i przyspieszonym).

**Tabela 4.7.** Parametry scenariuszy

| Scenariusz | Okno trendu PKB | Przyrost PKB $b_s$ (PPS/rok) | Mnożnik przyrostu ładowarek $m_s$ | PKB w 2040 r. (PPS) | Punkty ładowania w 2040 r. (na 100 tys. mieszk.) |
|---|---|---:|---:|---:|---:|
| Ostrożny | 2008–2025 | 1 075,00 | 0,75 | 49 942 | 189 |
| Bazowy | 2015–2025 | 1 460,78 | 1,00 | 55 728 | 238 |
| Przyspieszony | 2020–2025 | 1 904,91 | 1,25 | 62 390 | 288 |

Źródło: obliczenia własne. Punkt wyjścia wszystkich scenariuszy: PKB 2025 = 33 816,5 PPS, punkty ładowania 2025 = 39,79 na 100 tys. mieszkańców.

Scenariusze stanowią analizę wrażliwości i różnią się założeniami o dwóch zmiennych modelu. Tempo wzrostu PKB wyznaczono z danych historycznych dla trzech okien czasowych. Mnożniki przyrostu punktów ładowania 0,75 i 1,25 są założeniem własnym, czyli symetrycznym odchyleniem o ±25% od dopasowanej krzywej. Przy bazowej ścieżce PKB udział EV w 2040 r. wynosi wtedy od 35,6% do 40,6%, wobec 38,4% w scenariuszu bazowym. W 2030 r. scenariusze odpowiadają około 50, 62 i 74 tys. publicznych punktów ładowania (przy ludności z 1 stycznia 2025 r.), czyli 57–85% celu z Krajowych ram polityki (86 949, sekcja 3.2). Cel tego dokumentu na 2025 r. (23 670) zrealizowano według danych EAFO w około 61%. Porównanie jest przybliżone, ponieważ EAFO i Krajowe ramy mogą liczyć punkty inaczej, a cel obejmuje także lekkie pojazdy użytkowe. Otrzymane floty EV w 2040 r. (3,00–4,13 mln) są zbliżone do wartości przyjętych w KPEiK (3,01–4,26 mln). Nie jest to niezależna walidacja, ponieważ KPEiK zawiera założenia, a wynik modelu zależy od przyjętego trendu rejestracji (tabela 4.11).

![](../rysunki/Rys_4_4_sciezki_wejsciowe.png)

**Rysunek 4.4.** Ścieżki PKB per capita i liczby punktów ładowania w scenariuszach dla Polski. Źródło: obliczenia własne.

W scenariuszach nie uwzględniono osobnego impulsu regulacyjnego. Unijne przepisy wyznaczają dla producentów normy średnich emisji CO₂ nowych samochodów, w tym zerową emisję dla nowych samochodów osobowych od 2035 r.[^10], ale nie określają bezpośrednio udziału pojazdów BEV i PHEV w rejestracjach. Wpływ tych norm nie jest więc modelowany wprost: mógłby się przejawiać tylko pośrednio, przez ceny i ofertę pojazdów, których model nie obejmuje. Prognozowany udział EV należy zatem czytać jako wynik kontynuacji dotychczasowych trendów, a nie realizacji celów regulacyjnych.

## 4.5.2 Prognozowany udział EV w nowych rejestracjach

Tabela 4.8 i rysunek 4.5 przedstawiają prognozowany udział EV w nowych rejestracjach w Polsce.

**Tabela 4.8.** Prognozowany udział EV w nowych rejestracjach (%)

| Rok | Ostrożny | Bazowy | Przyspieszony |
|---|---:|---:|---:|
| 2025 (obserwacja) | 12,96 | 12,96 | 12,96 |
| 2026 | 11,9 | 12,5 | 13,1 |
| 2030 | 20,1 | 23,2 | 26,4 |
| 2035 | 26,3 | 31,7 | 37,7 |
| 2040 | 30,8 | 38,4 | 46,8 |

Źródło: obliczenia własne.

![](../rysunki/Rys_4_5_udzial_ev_scenariusze.png)

**Rysunek 4.5.** Udział EV w nowych rejestracjach w Polsce: dane historyczne i scenariusze do 2040 r. Źródło: obliczenia własne.

W scenariuszu bazowym udział EV rośnie z 12,96% w 2025 r. do 23,2% w 2030 r. i 38,4% w 2040 r., czyli około trzykrotnie. Rozpiętość między scenariuszami powiększa się z około 6 punktów procentowych w 2030 r. do 16 punktów w 2040 r. (od 30,8% do 46,8%). Tempo wzrostu słabnie z czasem, ponieważ zależność od liczby punktów ładowania jest logarytmiczna, a sama liczba punktów zbliża się do poziomu nasycenia.

Przyczyny wzrostu różnią się w czasie. W scenariuszu bazowym w latach 2025–2030 liczba punktów ładowania rośnie ponad czterokrotnie (z 39,8 do 169,2 na 100 tys. mieszkańców), co odpowiada za około 72% przyrostu logitu udziału EV, a pozostałe 28% wynika ze wzrostu PKB. Po 2035 r. liczba punktów ładowania prawie przestaje rosnąć (231 w 2035 r. i 238 w 2040 r.), więc dalszy wzrost udziału wynika niemal wyłącznie z PKB. W całym okresie 2025–2040 obie zmienne wnoszą zbliżony wkład (ładowarki około 52%). Oznacza to, że wynik zależy w istotnym stopniu od założonego poziomu nasycenia sieci ładowania, który – jak opisano wyżej – jest najmniej pewnym elementem scenariuszy.

W każdym scenariuszu prognoza na 2026 r. może być niższa niż obserwacja z 2025 r. (12,96%): w scenariuszu ostrożnym wynosi 11,9%, a w bazowym 12,5%. Wynika to z tego, że prognozy są wartościami z równania modelu bez korekty o resztę z ostatniego roku obserwacji. Wartość dopasowana przez model dla Polski w 2025 r. wynosi 10,0%, czyli o prawie 3 punkty procentowe mniej niż obserwowane 12,96%, a prognozy na 2026 r. (od 11,9% do 13,1%) rosną względem wartości dopasowanej, a nie względem obserwacji. Nie należy tego interpretować jako przewidywanego spadku rynku.

Przy interpretacji tabeli 4.8 trzeba pamiętać o ograniczeniach opisanych w sekcji 4.4. Model w próbie niedoszacowuje państw o najwyższym udziale EV (w Holandii obserwowane 59,1% wobec 51,6% dopasowanych), co może dotyczyć także górnego zakresu prognoz. Prognoza bazowa na 2040 r. jest natomiast odporna na wyłączenie pojedynczych państw o najwyższych udziałach z próby (od 37,8% do 40,5%, tabela 4.6). Scenariusze obejmują tylko niepewność co do ścieżek PKB i ładowarek, ale nie niepewność oszacowania współczynników ani zmian polityki, cen pojazdów czy technologii.

[^10]: [WKLEJ ŹRÓDŁO: rozporządzenie (UE) 2019/631 w wersji zmienionej rozporządzeniem (UE) 2023/851 – sprawdź publikację w Dz. Urz. UE oraz aktualny stan prawny]

# 4.2 Dane i zmienne modelu

Model oszacowano na danych panelowych z państw europejskich. Wariant wykorzystany w scenariuszach obejmuje 30 państw i 171 obserwacji z lat 2020–2025. Państwa mają różną liczbę obserwacji (26 z nich ma komplet sześciu lat), ponieważ nie dla wszystkich dostępne są dane o ładowarkach w każdym roku. Oparcie modelu na wielu państwach jest konieczne, bo polski rynek EV ma zbyt krótką historię, by samodzielnie oszacować zależności na kolejne piętnaście lat. Zestawienie zmiennych przedstawia tabela 4.1.

**Tabela 4.1.** Zmienne modelu i dane pomocnicze

| Zmienna | Rola w analizie | Definicja i jednostka | Okres |
|---|---|---|---|
| Udział EV w nowych rejestracjach | zmienna objaśniana | suma udziałów BEV i PHEV w nowych rejestracjach samochodów osobowych, % | 2008–2025 |
| PKB per capita (PPS) | zmienna objaśniająca | PKB w cenach bieżących na mieszkańca, w standardzie siły nabywczej | 2008–2025 |
| Punkty ładowania | zmienna objaśniająca | liczba publicznych punktów AC i DC na koniec roku na 100 tys. mieszkańców; w modelu ln(1 + L) | 2020–2025 |
| Relacja kosztu EV do benzyny | zmienna testowana w modelach porównawczych | koszt 100 km na prąd (18 kWh/100 km) podzielony przez koszt 100 km na benzynie (7 l/100 km) | 2008–2025 |
| Flota samochodów osobowych | przeliczenie na flotę | liczba samochodów osobowych w Polsce | 1999–2025 |

Udział EV pochodzi z danych Europejskiego Obserwatorium Paliw Alternatywnych (EAFO), które podaje oddzielnie udziały BEV i PHEV w nowych rejestracjach.[^1] W pracy zsumowano je do jednej kategorii EV, zgodnie z definicją przyjętą w sekcji 4.1.

Poziom zamożności opisuje PKB per capita w PPS, który uwzględnia różnice cen między państwami i dzięki temu lepiej niż PKB w euro oddaje realną siłę nabywczą.[^2] Dane Eurostatu za 2025 rok są wstępne, także dla Polski, i to właśnie ta wartość jest punktem wyjścia ścieżek PKB w scenariuszach.

Dostępność infrastruktury opisuje liczba publicznych punktów ładowania, którą również podaje EAFO,[^3] przeliczona na 100 tys. mieszkańców ludnością z 1 stycznia danego roku.[^4] Zmienna obejmuje tylko infrastrukturę publiczną, bez ładowarek domowych i firmowych, które w praktyce stanowią istotną część ładowania. W modelu użyto logarytmu, ponieważ liczba ładowarek różni się między państwami ponad pięćdziesięciokrotnie (od 19,7 na Malcie do 1 124,1 w Holandii w 2025 roku), a wpływ kolejnych punktów jest największy tam, gdzie sieć jest jeszcze rzadka. Wykres 4.2 pokazuje, że w 2025 roku państwa z gęstszą siecią mają zwykle wyższy udział EV. Polska (39,8 punktu i 13,0% udziału) należy do państw o rzadkiej sieci: spośród 29 państw tylko dwa mają jej mniej, a mediana wynosi 119 punktów. Wyraźnie odstaje Malta, mała wyspa z niewielką liczbą punktów i wysokim udziałem EV. Ponieważ dostępne są już dane za cały 2025 rok, w modelu przyjęto liczbę punktów AC i DC według stanu na koniec czwartego kwartału danego roku, zsumowaną dla obu rodzajów. W zbiorze obejmującym 33 państwa i lata 2020–2025 (198 obserwacji) dla 8 obserwacji brakuje danych o liczbie punktów i zostały one pominięte.

![Rys. 4.2](../rysunki/Rys_4_2_ladowarki_a_udzial_ev.png)

*Rys. 4.2. Publiczne punkty ładowania a udział EV w nowych rejestracjach w 2025 roku. Opracowanie własne na podstawie danych EAFO i Eurostatu.*

Relację kosztu EV do benzyny sprawdzono jako dodatkową zmienną, ale ostatecznie nie weszła ona do modelu scenariuszowego. Jest to relacja kosztów eksploatacji, a nie pełnego kosztu posiadania, ponieważ nie uwzględnia ceny zakupu, serwisu ani ubezpieczenia. Ceny energii elektrycznej pochodzą z Eurostatu,[^5] a ceny benzyny z biuletynu olejowego Unii Europejskiej.[^6] Ceny roczne obliczono jako średnie z notowań półrocznych (energia elektryczna) i tygodniowych (benzyna). W Polsce w 2025 roku relacja wynosiła 0,483, czyli przejechanie 100 km na prąd kosztowało około połowy kwoty potrzebnej na benzynę. Powody rezygnacji ze zmiennej opisano w sekcji 4.4.

Liczebność prób zależy od tego, które zmienne wymaga dany wariant modelu (tabela 4.2). Obserwacje z brakami w którejkolwiek z wymaganych zmiennych pominięto. Relacja kosztu nie jest dostępna dla części państw, w tym dla Norwegii, dlatego Norwegia występuje tylko w wariancie scenariuszowym.

**Tabela 4.2.** Liczebność prób dla poszczególnych wariantów modelu

| Wariant | Zmienne objaśniające | Obserwacje | Państwa | Okres |
|---|---|---:|---:|---|
| Podstawowy | PKB, relacja kosztu | 431 | 28 | 2009–2025 |
| Rozszerzony | PKB, relacja kosztu, ładowarki | 154 | 27 | 2020–2025 |
| Scenariuszowy | PKB, ładowarki | 171 | 30 | 2020–2025 |

Dane o flocie samochodów osobowych w Polsce pochodzą z Głównego Urzędu Statystycznego.[^7] W 2024 roku liczba samochodów spadła z 27,23 mln do 22,95 mln, czyli o 4,28 mln (15,7%), co widać na rysunku 4.3. Nie oznacza to rzeczywistego ubytku samochodów z dróg, lecz wynika z jednorazowej korekty rejestru CEPiK. Z dniem 10 czerwca 2024 roku wygasły decyzje o rejestracji pojazdów zarejestrowanych przed 14 marca 2005 roku, które od ponad dziesięciu lat nie miały ważnych badań technicznych ani ubezpieczenia OC.[^9] Dotyczyło to pojazdów, które w praktyce nie były już użytkowane, a figurowały jedynie w ewidencji. Po korekcie flota ponownie rosła: na koniec 2025 roku było 24 356 010 samochodów, czyli o 1,40 mln (6,1%) więcej niż rok wcześniej.

![Rys. 4.3](../rysunki/Rys_4_3_flota_gus.png)

*Rys. 4.3. Liczba samochodów osobowych w Polsce w latach 1999–2025. Opracowanie własne na podstawie danych GUS.*

Stan floty na koniec 2025 roku wynosi 24 356 010 samochodów i jest punktem wyjścia do prognozy floty całkowitej opisanej w sekcji 4.6. Korektę rejestru z 2024 roku potraktowano jako jednorazową zmianę poziomu, a nie jako trend, więc nie jest ona przenoszona na kolejne lata prognozy. Początkowa liczba pojazdów EV (235 300 w 2025 roku) pochodzi z danych EAFO.[^8]

---

## Miejsca na źródła (przypisy dolne)

Każdy przypis wklej w Wordzie jako przypis dolny w miejscu znacznika `[^n]`. W pliku zostawiłem podpowiedź, co tam wpisać (tytuł strony lub zbioru, adres, data dostępu).

[^1]: [WKLEJ ŹRÓDŁO: EAFO – nowe rejestracje BEV i PHEV, udział w nowych rejestracjach (eksporty dla każdego państwa). Adres, data dostępu.]
[^2]: [WKLEJ ŹRÓDŁO: Eurostat, zbiór `nama_10_pc` – PKB per capita w cenach bieżących, PPS. Adres, data dostępu.]
[^3]: [WKLEJ ŹRÓDŁO: EAFO – infrastruktura ładowania, publiczne punkty AC i DC, stan na koniec roku (Q4). Adres, data dostępu.]
[^4]: [WKLEJ ŹRÓDŁO: Eurostat, zbiór `tps00001` – ludność na 1 stycznia. Adres, data dostępu.]
[^5]: [WKLEJ ŹRÓDŁO: Eurostat, zbiór `nrg_pc_204` – ceny energii elektrycznej dla gospodarstw domowych. Adres, data dostępu.]
[^6]: [WKLEJ ŹRÓDŁO: Weekly Oil Bulletin Komisji Europejskiej – ceny benzyny Euro 95 z podatkami. Adres, data dostępu.]
[^7]: [WKLEJ ŹRÓDŁO: GUS, Bank Danych Lokalnych – samochody osobowe zarejestrowane w Polsce (zmienna 32561). Dane za lata 1999–2024 z eksportu tablicy TRAN_1733 z 13 września 2026 r., a za 2025 r. z API BDL z 30 grudnia 2026 r. Adres, data dostępu.]
[^8]: [WKLEJ ŹRÓDŁO: EAFO – flota pojazdów EV (BEV i PHEV) w Polsce za 2025 r. Dane dla Polski pochodzą z eksportu z 29 grudnia 2026 r., a dla pozostałych państw z 12 września 2026 r. Adres, data dostępu.]
[^9]: Ustawa z dnia 7 lipca 2023 r. o zmianie niektórych ustaw w celu ograniczania niektórych skutków kradzieży tożsamości, art. 17 ust. 1 (Dz.U. 2023 poz. 1394). Dostępne: https://dziennikustaw.gov.pl/DU/2023/1394. Dostęp: 12 grudnia 2026.

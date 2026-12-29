# 4.4 Wyniki estymacji, wybór modelu i walidacja

## 4.4.1 Wyniki estymacji

Tabela 4.4 przedstawia wyniki estymacji trzech wariantów modelu. Pod każdym współczynnikiem podano jego wartość p, która pokazuje, czy zmienna jest istotna statystycznie (wyjaśnienie poniżej tabeli). Współczynnik przy PKB podano w przeliczeniu na 1 000 PPS, a przy punktach ładowania przy zmiennej $\ln(1+L)$. Przeliczenie na 1 000 PPS zmienia wyłącznie jednostkę: w skali 1 PPS współczynnik w modelu scenariuszowym wynosi 0,0000378 i byłby w tabeli nieczytelny, a 1 000 PPS jest wielkością tego samego rzędu co roczny przyrost PKB per capita w Polsce w scenariuszach (od 1 075 do 1 905 PPS). Wszystkie współczynniki dotyczą logitu udziału EV, więc znak informuje o kierunku zależności, a siłę wpływu najłatwiej ocenić w skali szans, czyli stosunku udziału EV do udziału pozostałych napędów, $p/(1-p)$.

**Tabela 4.4.** Wyniki estymacji modeli

| Zmienna | Podstawowy | Rozszerzony | Scenariuszowy |
|---|---|---|---|
| Stała | −20,276 (3,000) | −5,947 (0,395) | −5,655 (0,441) |
| wartość p | < 0,001 | < 0,001 | < 0,001 |
| PKB per capita (na 1 000 PPS) | 0,354 (0,097) | 0,052 (0,008) | 0,038 (0,008) |
| wartość p | < 0,001 | < 0,001 | < 0,001 |
| Relacja kosztu K | 6,363 (4,504) | 0,319 (0,504) | – |
| wartość p | 0,158 | 0,527 | – |
| ln(1 + L) | – | 0,418 (0,052) | 0,506 (0,070) |
| wartość p | – | < 0,001 | < 0,001 |
| Obserwacje | 431 | 154 | 171 |
| Państwa | 28 | 27 | 30 |
| Okres | 2009–2025 | 2020–2025 | 2020–2025 |
| R² | 0,569 | 0,954 | 0,940 |

Zmienna objaśniana: logit udziału EV w nowych rejestracjach. W nawiasach podano błędy standardowe klastrowane według państwa. Współczynnik jest istotny statystycznie na poziomie 5%, gdy jego wartość p jest mniejsza niż 0,05. Źródło: obliczenia własne.

We wszystkich modelach współczynnik przy PKB jest dodatni i istotny: zamożniejsze państwa mają wyższy udział EV w rejestracjach. W modelach z infrastrukturą dodatni i istotny jest także współczynnik przy $\ln(1+L)$. W modelu scenariuszowym wzrost PKB o 1 000 PPS zwiększa logit o 0,038, czyli szanse na wybór EV rosną około 1,04 razy. Podwojenie liczby punktów ładowania zwiększa logit o około 0,35 ($0{,}506\cdot\ln 2$), a szanse rosną około 1,4 razy. Wyraźnie większy współczynnik przy PKB w modelu podstawowym (0,354) może wynikać z braku w nim infrastruktury, która jest skorelowana z zamożnością (korelacja PKB z $\ln(1+L)$ w próbie scenariuszowej wynosi 0,61), oraz z innej, dłuższej próby. Ta korelacja oznacza też, że wpływu obu zmiennych nie da się w pełni rozdzielić. Zależności opisane przez model są warunkowe: infrastruktura i adopcja rosną razem, więc nie wynika z nich, że rozbudowa sieci sama zwiększa udział EV.

Relacja kosztu $K$ jest nieistotna statystycznie w obu modelach, w których występuje. Współczynnik uznaje się za istotny, gdy wartość p, czyli prawdopodobieństwo otrzymania oszacowania co najmniej tak odległego od zera, jeśli rzeczywisty wpływ zmiennej wynosi zero, jest mniejsza niż przyjęty poziom istotności, tutaj 5%. Dla relacji kosztu wartości p wynoszą 0,158 w modelu podstawowym i 0,527 w rozszerzonym. Są więc wyraźnie większe niż 5%, co oznacza, że dane nie dają podstaw do odrzucenia hipotezy o zerowym wpływie tej zmiennej. Dla pozostałych współczynników we wszystkich modelach wartości p są mniejsze niż 0,001, więc ich istotność jest bardzo wyraźna. Współczynnik przy $K$ jest przy tym dodatni, czyli przeciwnie, niż sugeruje intuicja (droższy prąd względem benzyny powinien obniżać udział EV), ale ponieważ jest nieistotny, nie traktuje się go jako wyniku wymagającego interpretacji.

Wartości R² z tabeli 4.4 nie powinny być odczytywane jako miara jakości prognozy. Duża ich część wynika z efektów państw: same zmienne zero-jedynkowe państw dają w próbie scenariuszowej R² = 0,81, a R² within, czyli opisujące tylko zmiany w czasie w obrębie państw, wynosi 0,68. Ponadto modele oszacowano na różnych próbach, więc R² nie nadaje się do porównywania wariantów. Do tego służy walidacja poza próbą (sekcja 4.4.3).

## 4.4.2 Wybór modelu

Do prognoz wybrano wariant scenariuszowy, bez relacji kosztu. Zdecydowały trzy argumenty. Po pierwsze, relacja kosztu nie jest istotna statystycznie ani w pełnych próbach (p = 0,158 i p = 0,527), ani w modelu estymowanym na danych treningowych (p = 0,351). Po drugie, na tych samych obserwacjach testowych model bez kosztu przewiduje nieco lepiej niż model z kosztem (tabela 4.5). Po trzecie, rezygnacja z K pozwala wykorzystać większą próbę: 171 obserwacji i 30 państw zamiast 154 i 27, w tym Norwegię, dla której brakuje cen paliw.

Jest to decyzja specyfikacyjna i nie dowodzi, że koszty eksploatacji nie wpływają na wybór pojazdu. Różnice w walidacji są niewielkie. Relacja kosztu opisuje wyłącznie koszty paliwa i energii, a nie cenę zakupu, co mogło osłabić jej moc objaśniającą, jednak jest to jedynie przypuszczenie, którego nie weryfikowano. W scenariuszach brak $K$ oznacza, że nie uwzględniono zmian relacji cen prądu i paliw.

## 4.4.3 Walidacja historyczna

Zdolność modelu do przewidywania oceniono, estymując go na danych z lat 2020–2023 i porównując prognozy z obserwacjami z lat 2024–2025, których model nie widział. Błąd mierzono średnim błędem bezwzględnym (MAE) i pierwiastkiem błędu średniokwadratowego (RMSE), wyrażonymi w punktach procentowych (p.p.) udziału EV. Wyniki zawiera tabela 4.5.

**Tabela 4.5.** Wyniki walidacji historycznej (trening 2020–2023, test 2024–2025)

| Model | Próba | R² (test) | MAE (p.p.) | RMSE (p.p.) | Obserwacje testowe |
|---|---|---:|---:|---:|---:|
| Podstawowy (PKB, K) | podstawowa | 0,629 | 7,15 | 10,99 | 54 |
| Rozszerzony (PKB, K, ln L) | wspólna | 0,805 | 5,44 | 7,88 | 53 |
| Scenariuszowy (PKB, ln L) | wspólna | 0,820 | 5,26 | 7,58 | 53 |
| Scenariuszowy (PKB, ln L) | pełna | 0,782 | 6,66 | 10,25 | 58 |

Próba podstawowa obejmuje obserwacje dostępne dla modelu bez ładowarek (z PKB i relacją kosztu). Próba wspólna obejmuje obserwacje z kompletnymi danymi, także o ładowarkach i relacji kosztu, dzięki czemu dwa modele można porównać na tych samych obserwacjach. Próba pełna to wszystkie obserwacje dostępne dla modelu scenariuszowego i to jego wynik dotyczy modelu użytego w prognozach. Wyniki z różnych prób nie powinny być porównywane wprost. Źródło: obliczenia własne.

Dodanie infrastruktury ładowania wyraźnie zmniejsza błąd prognozy: MAE spada z 7,15 do 5,44 p.p., a RMSE z 10,99 do 7,88 p.p., przy czym próby testowe są nieco inne (54 i 53 obserwacje). Na wspólnej próbie model bez relacji kosztu jest nieznacznie lepszy niż z nią. Dla modelu użytego w prognozach średni błąd bezwzględny wynosi 6,66 p.p., a RMSE 10,25 p.p. Jest to wartość istotna na tle udziału EV w Polsce, który w latach 2023–2025 wynosił od 5,7% do 13,0%. Błędy dotyczą jednak wszystkich państw panelu, a nie tylko Polski, a test obejmuje zaledwie dwa lata, więc ma ograniczoną moc.

Zachowanie modelu dla Polski sprawdzono dodatkowo testem kroczącym. Dla każdego roku bazowego z lat 2022–2024 model oszacowano na danych do tego roku i prognozowano udział w roku następnym (próba wspólna, model bez relacji kosztu). Prognozy wyniosły 5,95%, 8,23% i 9,21% przy rzeczywistych 6,34%, 5,70% i 12,96%, co daje MAE 2,22 p.p. i RMSE 2,62 p.p. Model zawyżył więc udział w 2024 roku, gdy udział EV w Polsce spadł, i zaniżył go w 2025 roku, gdy wyraźnie wzrósł. Korekta prognozy o resztę z roku bazowego pogorszyła wyniki (MAE 3,06 p.p.), dlatego prognoz nie korygowano. Trzy prognozy to zbyt mało, by wyciągać stanowcze wnioski, więc test ma charakter diagnostyczny.

## 4.4.4 Odporność modelu

Sprawdzono też, czy wyniki nie zależą od pojedynczych państw. Model scenariuszowy oszacowano kolejno na próbach bez Norwegii, Holandii, Danii, Szwecji, Finlandii i Luksemburga, a następnie obliczono prognozę udziału EV w Polsce w 2040 roku dla scenariusza bazowego, opisanego w sekcji 4.5 (tabela 4.6).

**Tabela 4.6.** Odporność modelu scenariuszowego na wyłączenie wybranych państw

| Wyłączone państwo | Współczynnik przy ln(1 + L) | Udział EV w 2040 r. (scenariusz bazowy), % | Obserwacje |
|---|---|---|---:|
| brak (pełna próba) | 0,506 | 38,4 | 171 |
| Norwegia | 0,468 | 40,5 | 165 |
| Holandia | 0,509 | 37,9 | 165 |
| Dania | 0,502 | 37,8 | 165 |
| Szwecja | 0,507 | 38,3 | 165 |
| Finlandia | 0,501 | 37,9 | 165 |
| Luksemburg | 0,513 | 38,0 | 165 |

Źródło: obliczenia własne.

Współczynnik przy $\ln(1+L)$ pozostaje dodatni po wyłączeniu każdego z państw i mieści się w przedziale od 0,47 do 0,51. Prognoza na 2040 rok zmienia się niewiele: od 37,8% do 38,3% po wyłączeniu któregokolwiek z państw poza Norwegią. Największy wpływ ma Norwegia, po której wyłączeniu prognoza rośnie do 40,5%. Wynik nie oznacza pełnej odporności modelu na wszystkie zmiany próby, ale wskazuje, że prognoza nie opiera się na jednym państwie.

## 4.4.5 Wniosek

Do prognoz wybrano wariant scenariuszowy, w którym udział EV zależy od PKB per capita i liczby publicznych punktów ładowania. Jest najprostszy, wykorzystuje największą próbę, a dodanie relacji kosztu nie poprawia jego prognoz poza próbą. Jego wyniki należy jednak czytać ostrożnie: błąd walidacji wynosi około 7 p.p., szereg danych o ładowarkach jest krótki (2020–2025), a współczynniki opisują zależności warunkowe, a nie przyczynowe. Dlatego w sekcji 4.5 wyniki traktuje się jako scenariusze, a nie jako prognozy punktowe.

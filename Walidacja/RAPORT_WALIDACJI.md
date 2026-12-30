# Walidacja liczb w rozdziałach 1–4

Wynik: **371 z 372 sprawdzeń zgodnych**, 1 drobna uwaga do zaokrąglenia (pkt 4 poniżej). Szczegóły każdego sprawdzenia: [wyniki_walidacji.csv](wyniki_walidacji.csv). Skrypt do powtórzenia: [walidacja_liczb.py](walidacja_liczb.py) (uruchomienie: `.venv\Scripts\python.exe Walidacja\walidacja_liczb.py Walidacja\wyniki_walidacji.csv`).

## Jak sprawdzano

1. **Dane źródłowe → tabele panelowe.** Porównano pliki surowe (EAFO, Eurostat, Weekly Oil Bulletin, GUS) z tabelami używanymi w modelu: punkty ładowania (198 wierszy), udział EV w rejestracjach (515 wierszy), PKB Polski 2008–2025, ludność, ceny prądu i benzyny dla Polski 2025. Różnic nie ma.
2. **Model od zera.** Wszystkie trzy warianty modelu, walidację, test kroczący, odporność, scenariusze, flotę i energię przeliczono ponownie z tabel panelowych (statsmodels, scipy), bez użycia zapisanych wyników projektu. Porównano z każdą liczbą z tabel 4.2–4.15 i z tekstu rozdziału 4 (do ostatniej podanej cyfry).
3. **Rozdział 2 i 1.** Liczby o flocie, rejestracjach, punktach ładowania, rankingach i udziałach DC porównano z danymi EAFO.
4. **Rozdział 3.** Pobrano i przeszukano dokumenty pierwotne: KPEiK (tekst główny i załączniki 1–3), Krajowe ramy polityki (uchwała 149/2025), Plan Rozwoju Elektromobilności 2016. Przeliczono ktoe → TWh (1 ktoe = 11,63 GWh) i moc wg wzoru AFIR.

## Spójność liczb między rozdziałami

| Wielkość | Rozdz. 1 | Rozdz. 2 | Rozdz. 3 | Rozdz. 4 | Dane |
|---|---|---|---|---|---|
| Flota EV 2025 | ok. 235 tys. | ok. 235 tys. | 235 tys. | 235 300 | 235 300 |
| Udział EV we flocie 2025 | ok. 1% | ok. 1,0% | – | 1,0% | 1,01% |
| Udział EV w nowych rejestracjach 2025 | ok. 13% | ok. 13% | – | 12,96% | 12,96% |
| Punkty ładowania PL, koniec 2025 | – | 14,5 tys. | – | 39,8 na 100 tys. mieszk. | 14 521 = 39,79 na 100 tys. |
| Flota EV 2025 vs KPEiK | – | – | KPEiK 209–243 tys. | – | 235 300 mieści się w zakresie |
| Model 2040 (bazowy) vs KPEiK | – | – | WEM 3,01 / WAM 4,26 mln | 3,53 mln | w zakresie |

## Co zgadzało się z danymi

- **Tabele 4.4–4.8:** współczynniki, błędy standardowe, wartości p, R² (0,569 / 0,954 / 0,940), liczebności prób (431 / 154 / 171; 28 / 27 / 30 państw), walidacja (R², MAE, RMSE, obserwacje testowe 54 / 53 / 53 / 58), odporność (Tab. 4.6), test kroczący (5,95 / 8,23 / 9,21%; MAE 2,22, RMSE 2,62, z korektą 3,06), krzywa logistyczna (K = 238,9, r = 0,499, t0 = 2028,2), przyrosty PKB (1 075,00 / 1 460,78 / 1 904,91), prognozy udziału EV 2026–2040.
- **Tabele 4.9–4.15:** rejestracje 427 / 448 / 419 / 475 / 552 tys., trend 27,6 tys./rok, flota całkowita liczona od stanu GUS za 2025 r. (24 356 010; wzrost o 1,40 mln, 6,1%; 667 i 983 samochody na 1000 mieszkańców w 2025 i 2040 r.), flota EV, udziały we flocie (np. 9,9% w 2040 r. w scenariuszu bazowym), wrażliwość na założenie o rejestracjach (32,6 mln floty całkowitej przy stałych rejestracjach), energia (2 970 kWh na pojazd), średnia flota w roku (−5%), podsumowanie 2040. Plik BDL GUS 1999–2025 zgodny z wcześniejszym eksportem TRAN_1733 dla lat 1999–2024 (różnica 0).
- **Zdania opisowe rozdziału 4:** iloraz szans 1,04 i 1,4, korelacja PKB z ln(1+L) = 0,61, R² efektów państw 0,81 i R² within 0,68, wartość dopasowana dla Polski 2025 = 10,0%, Holandia 59,1% vs 51,6%, dekompozycja 72% / 28% i ok. 52%, 185 tys. rejestracji = 79% floty, +228 tys. (23% więcej), 959 i 629 samochodów na 1000 mieszkańców, p(K) = 0,351, +16% po aktualizacji EAFO (202 955 → 235 300).
- **Rozdział 3:** tabela 3.2 zgodna z KPEiK (Zał. 3 tab. 2.25–2.26; energia z Zał. 1 i 2: 57 / 230 / 591 / 1 127 ktoe WAM, 64 / 228 / 505 / 863 ktoe WEM), udziały OZE w transporcie 16,5 / 32,2 / 44,8%, „ponad 720 tys.” w 2030 r., 363 483 i 1 483 666 samochodów, 23 670 → 86 949 punktów, 306 stref, PRE 2016: 1 mln i 4,3 TWh, 24% i 65% (obliczenia).
- **Rozdział 4.7, kontrola założeń zużycia:** zużycie energii na 1 EV wg Eurostatu (nrg_bal_c) i floty EAFO: 3 165 / 2 809 / 2 978 / 2 486 kWh w 2022–2025 (średnia 2 860, ważona 2 750), poziom trolejbusów ok. 21 GWh, 0,49 TWh w 2025 r. wg Eurostatu vs 0,70 TWh (flota na koniec roku) i 0,56 TWh (średnia flota) z modelu, wzrost floty 2025 o 66%, 3 150–3 450 kWh z wartości KPEiK 21–23 kWh/100 km.
- **Rozdział 2:** rankingi i udziały z Rys. 2.2 i 2.5, szereg punktów ładowania z Rys. 2.6, seria udziału EV w rejestracjach z Rys. 2.4, flota z Rys. 2.3.

## Znalezione rozbieżności

| # | Gdzie | Było | Powinno być | Status |
|---|---|---|---|---|
| 1 | Rozdz. 2, faza 1 punktów ładowania | „oscylowała w granicach 2–3 tysięcy” (dla 2020–poł. 2022) | w 2020 r. ok. 0,5 → 1,6 tys., od 2021 r. 2–3 tys. | poprawione |
| 2 | Rozdz. 2.3.1 | „podano wyłącznie zmiany względne”, a w zdaniu są liczby bezwzględne (1 177, 502) i inne dane niż EAFO | doprecyzowano: EAFO podaje +52% punktów w 2025 r. i DC 31% → 42%, PSNM ma inne wartości, więc służą jako uzupełnienie | poprawione |
| 3 | Rozdz. 2.3.2 | „rekordową liczbę nowych punktów DC (1 732)” bez wskazania źródła (EAFO: +3 117 DC) | „według PSNM 1 732” | poprawione |
| 4 | Rozdz. 3.2 | wymagana moc 415 MW (2025) i 1 661 MW (2030) | 414 MW (413 525 kW) i 1 662 MW (1 661 736 kW); potwierdzone wzorem AFIR: 1,3 kW × BEV + 0,8 kW × PHEV, osobowe i lekkie użytkowe | poprawione |
| 5 | Rozdz. 4.5.1 | poziom nasycenia „około 189, 239 i 288” | wartości: 189,1 / 238,9 / 288,6, czyli po zaokrągleniu 189 / 239 / **289** | **nie zmieniałem**, drobne zaokrąglenie |

Pozycje 1–4 poprawiono w plikach `.md` i przebudowano odpowiednie `.docx` (`Rozdzial_2_poprawiony`, `Rozdzial_2_3_1_i_2_3_2_poprawione`, `Rozdzial_3`). Rozdziału 4 nie ruszałem.

## Uwagi, które nie są błędami liczbowymi

- **Rozdz. 4.5.1 i 4.8.2** piszą o zerowej emisji nowych samochodów od 2035 r. bez wzmianki o grudniowej propozycji KE (90%), którą opisują rozdziały 1 i 3. Warto dodać jedno zdanie dla spójności.
- **Zaokrąglenia w EAFO.** Udział EV w rejestracjach to suma dwóch udziałów (BEV i PHEV) podanych z dokładnością do 0,01 p.p., a liczba wszystkich rejestracji jest szacowana jako EV ÷ udział. Daje to błąd względny do ok. 0,1% (np. 598 tys. w 2025 r. ± ok. 0,5 tys.), bez wpływu na wyniki.
- **Walidacja poza próbą (4.4.3).** Państwa, których nie ma w okresie treningowym, dostają efekt stały równy kategorii odniesienia. Dotyczy to 1 obserwacji testowej (Malta 2025) w próbach 53- i 58-elementowych, więc wpływ jest pomijalny. Opis tego w tekście nie jest potrzebny.
- **PSNM a EAFO.** Obie liczby ładowarek są w tekście rozdziału 2, ale różnią się (np. DC: 37% wg PSNM, 42% wg EAFO). Tekst to sygnalizuje.

## Czego ten raport nie obejmuje

Liczb przepisanych ze źródeł, które nie są dokumentami urzędowymi ani danymi z projektu, nie przeliczałem ponownie: IEA GEVO 2026 i BNEF (rozdz. 2.1.2, 2.3.2), Barometr PSNM i raporty PSNM (rozdz. 2.3), komunikaty KE, PE, Rady UE i NFOŚiGW oraz dane o programie NaszEauto (rozdz. 3). Zostały sprawdzone podczas pisania, a ich pola `[WKLEJ ŹRÓDŁO]` / `[DO UZUPEŁNIENIA]` wymagają uzupełnienia przez Ciebie.

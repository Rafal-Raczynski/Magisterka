# Przegląd literatury w zakresie rynku pojazdów elektrycznych w Polsce

## Charakterystyka techniczna i klasyfikacja pojazdów z napędem elektrycznym

### Klasyfikacja układów napędowych

Rozwój technologiczny w sektorze motoryzacyjnym doprowadził do powstania do konieczności klasyfikowania pojazdów z napędem elektrycznym. Niezbędne jest precyzyjne zdefiniowanie i sklasyfikowanie dostępnych rozwiązań. Pojazdy elektryczne można wyróżnić na:

- **Pojazdy całkowicie elektryczne** (ang. *Battery Electric Vehicles*-- BEV) - są to pojazdy napędzane wyłącznie energią elektryczną, więc nie posiadają silnika spalinowego ani nie korzystają z żadnego rodzaju płynnego paliwa. Pojazdy te wykorzystują zazwyczaj duże pakiety baterii, aby zapewnić zadowalający zasięg \[1\].

- **Pojazdy hybrydowe typu plug-in** (ang. *Plug-In Hybrid Electric Vehicles* - PHEV) - są to pojazdy hybrydowe napędzane konwencjonalnym silnikiem spalinowym oraz silnikiem elektrycznym, który można ładować z zewnętrznego źródła zasilania. Pojazdy PHEV mogą zmagazynować wystarczającą ilość energii elektrycznej z sieci żeby zmniejszyć zużycie paliwa w standardowych warunkach jazdy \[1\]. Przykładem takiego samochodu może być Mitsubishi Outlande PHEV \[2\], który jest wyposażony w baterię o pojemności 20kWh i pozwala na przejechanie w trybie elektrycznym około 60 km. Należy jednak pamiętać, że rzeczywiste zużycie paliwa w pojazdach PHEV jest często wyższe niż deklarują to producenci \[3\].

- **Hybrydowe pojazdy elektryczne** (ang. Hybrid Electric Vehicles-- HEV) - są to pojazdy napędzane połączeniem konwencjonalnego silnika spalinowego i silnika elektrycznego. Główną różnicą w stosunku do PHEV jest to, że pojazdów HEV nie można podłączyć do zewnętrznej sieci elektrycznej. Bateria zasilająca silnik elektryczny jest ładowana dzięki energii generowanej przez silnik spalinowy oraz dzięki rekuperacji energii kinetycznej podczas hamowania. Podczas gdy Toyota Prius 4. generacji posiadała baterię 1,3 kWh, pozwalającą teoretycznie na zasięg do 25 km w trybie całkowicie elektrycznym, nowsze układy hybrydowe (np. w modelach Toyota Corolla Cross czy Honda Civic e:HEV) skupiają się na płynnym przełączaniu napędów, optymalizując zużycie paliwa w ruchu miejskim bez konieczności długotrwałej jazdy w trybie wyłącznie elektrycznym \[1\].

- **Pojazdy elektryczne z ogniwami paliwowymi** (ang. *Fuel Cell Electric Vehicles* -FCEV) - Wyposażone są w silnik elektryczny zasilany energią z reakcji sprężonego wodoru oraz tlenu pobieranego z powietrza. Jedynym produktem ubocznym tego procesu jest woda. Choć pojazdy te uznaje się za bezoemisyjne, warto podkreślić, że większość wykorzystywanego obecnie wodoru jest nadal pozyskiwana z gazu ziemnego \[1\], mimo rosnącego znaczenia tzw. zielonego wodoru. Istotnym przykładem w tej kategorii pozostaje Hyundai Nexo FCEV \[4\] , oferujący zasięg 826 km. Samochody tego typu posiadają również możliwość bardzo szybkiego ładowania, jednakże jest to początkująca technologia i trudno określić w jakim kierunku będzie się rozwijała.

- **Pojazdy elektryczne o rozszerzonym zasięgu** (ang. *Extended-range EVs*-ER-EV) - Kolejną grupę stanowią samochody, których architektura napędowa w dużej mierze pokrywa się z konstrukcją aut w pełni elektrycznych (BEV), jednak została uzupełniona o dodatkową jednostkę spalinową. W układach typu ER-EV silnik ten pełni wyłącznie funkcję pokładowego generatora prądu ładującego akumulatory i nie posiada mechanicznego połączenia z kołami napędowymi pojazdu. Przykładem powrotu do tego rozwiązania w najnowszych strategiach motoryzacyjnych są nadchodzące, nowoczesne konstrukcje BMW, takie jak planowany model iX5 REx oraz nowe pojazdy oparte na architekturze Neue Klasse, gdzie producent ponownie stawia na technologię *range extendera* w celu znacznego wydłużenia zasięgu. Sama koncepcja ulega współcześnie dalszej ewolucji, czego rynkowym przykładem jest również Mazda MX-30 e-Skyactiv R-EV, w której do generowania energii elektrycznej w czasie jazdy zaprzęgnięto kompaktowy silnik z tłokiem obrotowym (Wankla).

### Technologie magazynowania energii

### Standardy i parametry ładowania pojazdów

Wraz z dynamicznym rozwojem elektromobilności nastąpiło również ujednolicenie nazewnictwa elementów infrastruktury ładowania. Zgodnie z wytycznymi unijnego rozporządzenia ws. rozwoju infrastruktury paliw alternatywnych (AFIR) \[5\] oraz normami technicznymi, infrastrukturę można podzielić na następujące poziomy:

- **Strefa ładowania** (ang. Charging pool) - obejmuje jedną lub więcej stacji ładowania w danej lokalizacji wraz z przylegającymi do nich dedykowanymi miejscami parkingowymi. Cała strefa jest obsługiwana przez jednego operatora w jednym miejscu i posiada określone współrzędne GPS.

- **Stacja ładowania** (ang. Charging station) - Fizyczna instalacja obejmująca jeden lub więcej punktów ładowania. Posiada wspólny interfejs identyfikacji użytkownika (np. czytniki RFID, przyciski, ekrany lub systemy automatycznej identyfikacji \"Plug & Charge\") \[6\].

- **Punkt ładowania** (ang. Charging point) - Interfejs pozwalający na dostarczenie energii elektrycznej do tylko jednego pojazdu w danym czasie. Może posiadać kilka różnych złączy, jednak w danym momencie prąd może płynąć tylko przez jedno z nich. Liczba punktów ładowania na stacji odpowiada liczbie dedykowanych miejsc parkingowych.

- **Złącze** (ang. Connector): Fizyczny interfejs łączący punkt ładowania z pojazdem. Może to być wtyczka na kablu, wtyczka zintegrowana ze stacją (typowe dla szybkiego ładowania), płyta indukcyjna lub pantograf.

Schemat hierarchii został przedstawiony na Rys. 2.1 i pokazuje minimalne wymagania konstrukcyjne. ładowania musi składać się z co najmniej jednej stacji ładowania, jednego punktu ładowania i jednego złącza. W podanym na schemacie przykładzie zilustrowano rozbudowaną strukturę, która łącznie zawiera 1 strefę ładowania, w skład której wchodzą 3 stacje ładowania, 6 punktów ładowania oraz 12 złączy.

.

![Rys. 2.1. Schemat hierarchii infrastruktury ładowania pojazdów elektrycznych. Opracowanie własne na podstawie \[6\].](../rysunki/Rys_2_1_hierarchia_infrastruktury_ladowania.png)

Sieć elektroenergetyczna dostarcza prąd przemienny (AC), podczas gdy bateria pojazdu elektrycznego do zmagazynowania energii wymaga prądu stałego (DC). Miejsce umieszczenia przekształtnika ustala ostateczny rodzaj ładowania:

- **Ładowanie prądem przemiennym (AC)**: Konwersja prądu z AC na DC odbywa się wewnątrz pojazdu. Moc ładowania jest tu fizycznie ograniczona wydajnością pokładowego konwertera wbudowanego w dany model samochodu

- **Ładowanie prądem stałym (DC)**: Konwersja z AC na DC ma miejsce poza pojazdem, w samej stacji ładowania. Stacja ma bezpośredni kontakt z baterią pojazdu , co umożliwia transfer energii z dużą mocą, często przekraczającą 22 kW.

Pojęcie trybu odnosi się do zastosowanej technologii ładowania, obejmującej przepustowość, komunikację oraz kwestie bezpieczeństwa. Wyróżnia się cztery podstawowe tryby \[7\]:

- **Tryb 1:** Ładowanie z tradycyjnego gniazdka 230 V (AC). Z uwagi na brak komunikacji z pojazdem, a tym samym niższy poziom bezpieczeństwa, moc jest w tym wypadku ograniczona normami do maksymalnie 2,3 kW (jednofazowo, 10A).

- **Tryb 2**: Ładowanie za pomocą kabla wyposażonego w zintegrowany moduł kontrolny ICCB (In-Cable Control Box). Maksymalna dostarczana moc w tym trybie może wynosić do 7,4 kW (przy 32A jednofazowo) lub 22 kW (przy 32A trójfazowo).

- **Tryb 3**: Standardowe ładowanie AC, w którym odpowiednia moc jest dobierana na podstawie bezpośredniej komunikacji między stacją a pojazdem. Publiczne stacje w tym trybie oferują najczęściej moc rzędu 11 kW, 22 kW, a sporadycznie 43 kW. W trybach 1--3 konwersja prądu zachodzi zawsze w pojeździe.

- **Tryb 4**: Ładowanie prądem stałym (DC), stosowane przede wszystkim w stacjach szybkiego ładowania. Konwersja prądu z AC na DC zachodzi w samej stacji, co pozwala ominąć pokładowy konwerter w pojeździe. Kabel jest zintegrowany ze stacją na stałe. Dostarczana moc wynosi tu zazwyczaj od 50 kW do 175 kW, przy czym stale rozwijane są urządzenia o wyższych przepustowościach.

Szczegółowy podział punktów ładowania ze względu na maksymalną moc wyjściową oraz rodzaj dostarczanego prądu przedstawia [Tabela 2.1](#_Ref225100271). Zgodnie z wytycznymi unijnego rozporządzenia AFIR, urządzenia ładujące klasyfikuje się w dwóch głównych kategoriach, ściśle powiązanych z opisanymi wyżej sposobami konwersji energii.

Kategoria 1 odnosi się do punktów ładowania prądem przemiennym (AC), określanych powszechnie jako punkty normalnej mocy. Obejmuje ona jednofazowe urządzenia wolne (o mocy poniżej 7,4 kW) oraz trójfazowe urządzenia średnio-szybkie (od 7,4 kW do 22 kW) i szybkie (powyżej 22 kW). Z kolei Kategoria 2 dotyczy stacji wykorzystujących prąd stały (DC), definiowanych w przepisach jako punkty dużej mocy. W tej grupie rozróżnia się stacje wolne (poniżej 50 kW), szybkie (od 50 kW do poniżej 150 kW) oraz dwa poziomy urządzeń ultraszybkich: Poziom 1 (od 150 kW do poniżej 350 kW) i Poziom 2 (generujące moc równą 350 kW lub wyższą). Taka klasyfikacja umożliwia precyzyjne określenie wydajności poszczególnych stacji oraz ułatwia planowanie i standaryzację europejskiej infrastruktury elektromobilności.

  ---------------------------------------------------------------------------------------------------------------------------
  Kategoria          Podkategoria                                    Moc wyjściowa          Definicja zgodnie z art. 2 AFIR
  ------------------ ----------------------------------------------- ---------------------- ---------------------------------
  Kategoria 1 (AC)   Wolny punkt ładowania AC, jednofazowy           P \< 7,4 kW            Punkt ładowania normalnej mocy

  Kategoria 1 (AC)   Średnio-szybki punkt ładowania AC, trójfazowy   7,4 kW ≤ P ≤ 22 kW     Punkt ładowania normalnej mocy

  Kategoria 1 (AC)   Szybki punkt ładowania AC, trójfazowy           P \> 22 kW             Punkt ładowania normalnej mocy

  Kategoria 2 (DC)   Wolny punkt ładowania DC                        P \< 50 kW             Punkt ładowania dużej mocy

  Kategoria 2 (DC)   Szybki punkt ładowania DC                       50 kW ≤ P \< 150 kW    Punkt ładowania dużej mocy

  Kategoria 2 (DC)   Poziom 1 -- Ultraszybki punkt ładowania DC      150 kW ≤ P \< 350 kW   Punkt ładowania dużej mocy

  Kategoria 2 (DC)   Poziom 2 -- Ultraszybki punkt ładowania DC      P ≥ 350 kW             Punkt ładowania dużej mocy
  ---------------------------------------------------------------------------------------------------------------------------

  : Tabela 2.1. Kategorie punktów ładowania pojazdów elektrycznych na podstawie mocy wyjściowej zgodnie z rozporządzeniem AFIR. Opracowanie własne na podstawie \[6\]

Zgodnie z informacjami Europejskiego Obserwatorium Paliw Alternatywnych (EAFO), standardy złączy i gniazd w pojazdach elektrycznych różnią się w zależności od regionu geograficznego, co ma kluczowy wpływ na globalną interoperacyjność infrastruktury ładowania. Wyróżnia się następujące główne standardy \[6\]:

- **Europa (Typ 2 i CCS Combo 2)**: Zgodnie z dyrektywą w sprawie infrastruktury paliw alternatywnych \[8\],w celu zapewnienia pełnej interoperacyjności, wszystkie publicznie dostępne punkty ładowania w Unii Europejskiej muszą być obecnie wyposażone w ściśle określone standardy wtyczek. W przypadku ładowania prądem przemiennym (AC) o normalnej i dużej mocy wymagane są gniazda lub złącza Typu 2, znane powszechnie jako „Mennekes", natomiast stacje ładowania prądem stałym (DC) o dużej mocy muszą posiadać złącza systemu kombinowanego CCS/Combo 2. Choć dyrektywa AFID nie zabrania instalowania na stacjach dodatkowych, innych typów złączy, jej wprowadzenie mocno ujednoliciło rynek. Przed jej przyjęciem w Europie funkcjonowało wiele punktów ładowania AC z innymi wtyczkami, jednak narzucenie Typu 2 praktycznie zakończyło tę różnorodność. Podobny trend widać w przypadku ładowania prądem stałym -- o ile przez pewien czas powszechną praktyką rynkową było wyposażanie stacji o mocy 50 kW w dodatkowe złącza CHAdeMO, to obecnie coraz więcej operatorów infrastruktury dużej mocy decyduje się na montowanie wyłącznie złączy CCS/Combo 2.

- **Ameryka Północna i Japonia (SAE J1772 i J3068):** Na tych rynkach dominuje standard J1772 (często określany jako Typ 1) przeznaczony do jednofazowego ładowania AC. Różnice względem Europy wynikają w dużej mierze z faktu, że amerykańska sieć energetyczna dostarcza napięcie 120 V, podczas gdy europejska 230 V. Amerykańska wersja szybkiego złącza CCS (Combo 1) również różni się mechanicznie od wariantu europejskiego. Do ładowania trójfazowego wykorzystuje się tam standard J3068, który opiera się na budowie europejskiego złącza Typ 2.

- **Japonia (CHAdeMO):** Jest to oficjalny, japoński standard ładowania prądem stałym (DC), opracowany pierwotnie przez firmę TEPCO. Mimo jego globalnej obecności na stacjach o mocy 50 kW, znaczenie CHAdeMO w Europie systematycznie maleje. Wynika to z decyzji japońskich (a także niektórych francuskich) producentów, którzy zaczęli wyposażać pojazdy kierowane na rynek europejski w wejścia CCS.

- **Chiny (GB/T 20234.2 i 20234.3):** Oficjalne chińskie standardy krajowe (Guobiao). Złącze GB/T 20234.2 odpowiada za ładowanie prądem przemiennym (AC), natomiast GB/T 20234.3 za ładowanie prądem stałym (DC). Rozwiązania te nie są stosowane poza Chinami.

- **Tesla:** Na większości światowych rynków (poza UE) producent stosuje autorski, uniwersalny standard złącza obsługujący zarówno prąd AC, jak i DC. Strategia ta została jednak dostosowana do wymogów unijnych -- od końca 2018 roku wszystkie pojazdy marki Tesla przeznaczone na rynek europejski są fabrycznie wyposażane w europejskie wejścia CCS, a sieć stacji „Supercharger" na terenie Europy jest sukcesywnie modernizowana o zgodne z tym standardem wtyczki.

> //grafika

## Analiza ewolucji i aktualnego stanu polskiej floty samochodów elektrycznych

W celu uzyskania pełnego obrazu rozwoju i opisania aktualnego stanu polskiej floty samochodów elektrycznych w pierwszej kolejności porównano ją z resztą krajów europejskich. Jak zilustrowano na Rys. 2.2, procentowy udział samochodów elektrycznych (zarówno w pełni elektrycznych BEV, jak i hybryd typu plug-in PHEV) w całej flocie samochodowej pokazuje wyraźny podział Europy na rynki rozwinięte oraz te znajdujące się we wczesnej fazie transformacji.

Bezapelacyjnym liderem zestawienia pozostaje Norwegia, gdzie zelektryfikowane pojazdy stanowią już około 30% całej floty samochodowej. Kolejne miejsca zajmują kraje nordyckie (Islandia, Dania, Szwecja) z wynikami rzędu 12-16%. Na tym tle pozycja Polski jest wciąż marginalna. Z udziałem oscylującym poniżej 1% (ok. 0,6%), Polska plasuje się na końcu europejskiej stawki, wyprzedzając jedynie Cypr. Dane te jednoznacznie wskazują, że choć transformacja w Polsce już się rozpoczęła, rynek ten wciąż charakteryzuje się ogromnym, niewykorzystanym potencjałem i znacznym zapóźnieniem strukturalnym względem Europy Zachodniej i Północnej.

![Rys. 2.2. Wykres przedstawiający procentowy udział floty samochodów elektrycznych według kraju w Europie w 2024 roku. Opracowanie własne na podstawie danych \[9\]](../rysunki/Rys_2_2_udzial_floty_ev_europa_2024.png)

Mając świadomość pozycji Polski wśród europejskich państw przeanalizowana zostanie dynamika wzrostu polskiej floty. Analiza bezwzględnej liczby pojazdów EV w Polsce napawa optymizmem, wykazując charakter silnie wykładniczy. Rys. 2.3 przedstawia rozwój liczby samochodów zelektryfikowanych (BEV + PHEV) na polskich drogach w latach 2008-2025.

Przez ponad dekadę (2008--2018) rynek ten znajdował się w fazie stagnacji - roczne przyrosty były minimalne, a całkowita liczba aut nie przekraczała kilku tysięcy sztuk. Zauważalny punkt zwrotny nastąpił na przełomie lat 2019/2020. Od tego momentu krzywa przyrostu idzie widocznie w górę. O ile w 2020 roku polska flota liczyła zaledwie kilkanaście tysięcy sztuk, to w 2023 zbliżyła się już do granicy 100 000 pojazdów. Prognozy i dane dla roku 2025 wskazują na spektakularne przekroczenie progu 200 000 zarejestrowanych aut BEV i PHEV. Taka dynamika dowodzi, że infrastruktura, podaż pojazdów oraz systemy zachęt (np. programy dotacyjne) zaczęły w Polsce przynosić widoczne efekty.

![Rys. 2.3. Wykres przedstawiający rozwój floty samochodów elektrycznych w Polsce w 2024 roku. Opracowanie własne na podstawie danych \[10\].](../rysunki/Rys_2_3_flota_ev_polska.png)

Jeszcze lepszym wskaźnikiem oceniającym bieżące nastroje konsumenckie i tempo adaptacji nowych technologii jest procentowy udział pojazdów zelektryfikowanych wyłącznie w nowych rejestracjach pojazdów (Rys. 2.4).

Do roku 2019 samochody elektryczne stanowiły ułamek procenta (poniżej 1%) wszystkich aut wyjeżdżających z polskich salonów. Kolejne lata (2020--2023) przyniosły stabilny, liniowy wzrost tego wskaźnika, windując go do poziomu ponad 6% w 2023 r. Wykres ukazuje interesującą korektę w roku 2024, kiedy to odnotowano delikatny spadek udziału nowych rejestracji (do ok. 5,7%). Mogło to być podyktowane chwilowym ochłodzeniem rynku, zawirowaniami w łańcuchach dostaw lub wyczekiwaniem konsumentów na nowe programy wsparcia i tańsze modele pojazdów. Wpływ na to mogą mieć również dane Głównego Urzędu Statystycznego, które zanotowały korektę całkowitej ilości aut (temat ten zostanie rozwinięty przy okazji modelu predykcyjnego ilości samochodów elektrycznych). Niemniej jednak, rok 2025 obrazuje potężne odbicie i radykalny wzrost -- udział BEV i PHEV w nowych rejestracjach w Polsce wystrzelił do poziomu ok. 13%. Oznacza to, że obecnie już co ósmy nowy samochód rejestrowany w kraju posiada możliwość ładowania z gniazdka.

Podsumowując, chociaż polska flota samochodowa na tle europejskich liderów wciąż pozostaje w dużej mierze konwencjonalna, ostatnie dane sygnalizują historyczny punkt zwrotny. Wszystko wskazuje na to, że w najbliższych latach czeka nas jeszcze bardziej gwałtowny, niemal wykładniczy wzrost rejestracji. Będzie on napędzany rosnącą podażą przystępnych cenowo modeli oraz systematycznie zagęszczaną siecią stacji ładowania, co skutecznie eliminuje obawy o zasięg. Dodatkowym katalizatorem zmian są unijne regulacje, rosnąca presja na zero emisyjność oraz rozwój rynku wtórnego. Czynniki te sprawią, że elektromobilność w Polsce szybko ewoluuje w zjawisko w pełni masowe, pozwalając na dynamiczne niwelowanie dystansu do europejskiej czołówki.

![Rys. 2.4. Wykres przedstawiający procentowy udział nowych rejestracji samochodów elektrycznych w Polsce. Opracowanie własne na podstawie danych \[10\].](../rysunki/Rys_2_4_udzial_ev_nowe_rejestracje.png)

## Rozwój ogólnodostępnej i prywatnej infrastruktury ładowania w Polsce

Europejskie statystyki jasno pokazują, że Polska musi zintensyfikować rozbudowę sieci ładowania, aby sprostać rosnącemu rynkowi elektromobilności. Masowa transformacja transportu nie będzie możliwa bez niezawodnej infrastruktury, która rozwija się w naszym kraju dwutorowo: w wymiarze publicznym oraz prywatnym. Sieć ogólnodostępna - a zwłaszcza szybkie stacje ładowania (DC) przy głównych trasach - pełni rolę strategiczną, decydując o użyteczności aut w długich podróżach i niwelując u kierowców lęk przed zasięgiem. Z kolei infrastruktura prywatna (domowe urządzenia typu wallbox czy ładowarki w miejscach pracy) stanowi faktyczny fundament codziennej eksploatacji, pozwalając na najtańsze i najwygodniejsze ładowanie pojazdu w czasie jego długiego postoju. Zrozumienie dynamiki rozwoju obu tych segmentów, a także identyfikacja barier administracyjnych i technicznych, jest niezbędne do oceny realnej gotowości polskiego rynku na rosnącą flotę aut zeroemisyjnych.

Wykres obrazujący liczbę punktów ładowania (AC i DC) Rys. 2.5 w Europie wskazuje na wyraźny podział kontynentu i zróżnicowaną gotowość państw na rozwój elektromobilności:

- **Dominacja Zachodu:** Liderami zestawienia są Holandia, Niemcy i Francja (od 180 tys. do ponad 200 tys. punktów). O ile Holandia opiera się głównie na gęstej sieci punktów prądu przemiennego (AC), o tyle Niemcy i Francja wyraźnie inwestują również w stacje szybkiego ładowania (DC).

- **Pozycja Polski:** Nasz kraj (oznaczony na czerwono) plasuje się w połowie stawki z wynikiem kilkunastu tysięcy punktów, zdominowanych przez wolniejsze ładowarki AC.

- **Kontekst regionalny:** Choć dzieli nas potężny dystans do zachodniej czołówki, Polska wypada korzystnie na tle państw regionu, wyprzedzając m.in. Czechy, Węgry i Słowację. Wykres dowodzi, że budowa polskiego ekosystemu EV ma już pewne fundamenty, ale przejście do skali masowej wymaga skokowego wzrostu inwestycji.

![Rys. 2.5. Wykres przedstawiający łączną liczbę punktów ładowania AC i DC w krajach Europy w 2026 r. Opracowanie własne na podstawie danych \[11\].](../rysunki/Rys_2_5_punkty_ladowania_europa.png)

> Wykres liniowy Rys. 2.6 obrazuje kwartalny rozwój łącznej liczby punktów ładowania (AC i DC) w Polsce od początku 2020 roku do pierwszego kwartału 2026 roku. Analiza krzywej pozwala wyodrębnić trzy wyraźne fazy budowy tej infrastruktury:

- **Początkowa stagnacja i wahania (2020 - połowa 2022 r.):** W pierwszych analizowanych kwartałach rozwój był dość powolny, a wręcz niestabilny (wyraźny spadek w drugiej połowie 2021 r., co mogło wynikać np. z porządkowania rejestrów lub zawirowań rynkowych). Liczba punktów oscylowała wtedy w granicach 2--3 tysięcy.

- **Wyraźne odbicie i stabilizacja (koniec 2022 - 2023 r.):** Od trzeciego kwartału 2022 roku widać stały, konsekwentny trend wzrostowy. Baza ładowarek zaczyna rosnąć w zauważalnym tempie, zbliżając się do poziomu ponad 6 tysięcy punktów na koniec 2023 roku.

- **Faza dynamicznej ekspansji (2024 - Q1 2026 r.):** Ostatnie dwa lata to okres skokowego przyspieszenia inwestycji. Względem roku 2023 sieć powiększyła się ponad dwukrotnie -- przebiła barierę 10 tysięcy ładowarek na początku 2025 roku, by w pierwszym kwartale 2026 osiągnąć pułap ponad 14,5 tysiąca.

> Krzywa jednoznacznie udowadnia, że rynek polskiej infrastruktury ładowania po początkowych trudnościach wszedł w fazę silnej i regularnej ekspansji. Taka historyczna dynamika wzrostu stanowi bardzo solidną zmienną objaśniającą przy budowie modeli ekonometrycznych i prognozowaniu długoterminowego tempa rejestracji pojazdów zeroemisyjnych w kolejnych dekadach.

![Rys. 2.6. Rozwój łącznej ilości punktów ładowania w Polsce. Opracowanie własne na podstawie danych \[12\].](../rysunki/Rys_2_6_punkty_ladowania_polska.png)

Przejście z silników spalinowych na elektryczne to nie tylko zmiana - to duża zmiana w sposobie, w jaki konsumenci i firmy myślą o transporcie. Analizując aktualne raporty rynkowe oraz badania opinii, można zauważyć, że rozwój elektromobilności stoi w rozroku między ekscytacją nową technologią a twardymi, codziennymi ograniczeniami infrastrukturalnymi i finansowymi.

### Bariery

Mimo rosnącej świadomości, w badaniach opinii wciąż wyraźnie wybrzmiewają obawy, które spowalniają decyzję o przesiadce na prąd:

- **Wysoki próg wejścia (cena zakupu):** To najczęstszy argument. Nawet jeśli jazda na prądzie bywa tańsza, cena katalogowa aut EV wciąż stanowi zaporę. Jak wskazuje *Barometr Nowej Mobilności 2024* (PSNM, 2024), aby większość Polaków realnie rozważyła zakup, średnia cena „elektryka" musiałaby spaść o około 23%.

- **Lęk przed rozładowaniem (Range Anxiety) i deficyt ładowarek:** Kierowcy obawiają się, że utkną w trasie z pustą baterią. Ten psychologiczny dyskomfort potęguje stan infrastruktury. Z analiz rynkowych (m.in. Eaton, 2025) wynika, że choć punktów przybywa, ponad połowa ogólnodostępnych stacji w Polsce ma zbyt niską moc, by sprostać oczekiwaniom kierowców, którzy chcą naładować auto w maksymalnie 20 minut.

- **Wyzwania w obszarach miejskich:** O ile właściciele domów mogą ładować auta w nocy ze zwykłego gniazdka, o tyle mieszkańcy bloków stają przed logistycznym wyzwaniem. Brak infrastruktury na osiedlach skutecznie zniechęca mieszkańców aglomeracji i jest często podnoszony w literaturze jako fundamentalny hamulec rozwoju EV.

### Stymulanty

Z drugiej strony, rynek rośnie, napędzany przez mocne czynniki, które przyciągają nowych użytkowników:

- **Tania eksploatacja i systemy dopłat:** Zgodnie z badaniem PSNM (2024), pragmatyzm wygrywa z ekologią - głównym motywatorem zakupu są dziś niższe koszty eksploatacji (wskazuje na to 56% ankietowanych). Dodatkowo, państwowe dopłaty (np. program „Mój Elektryk") realnie skracają okres zwrotu z inwestycji.

- **Spadek cen technologii bateryjnych:** Jak zauważa Międzynarodowa Agencja Energetyczna w raporcie *Global EV Outlook 2024* (IEA, 2024), koszty produkcji akumulatorów sukcesywnie spadają, m.in. dzięki upowszechnieniu i optymalizacji masowej produkcji ogniw. W perspektywie najbliższych lat ma to doprowadzić do cenowego zrównania aut EV i spalinowych na głównych rynkach.

- **Przywileje miejskie:** Możliwość ominięcia korków buspasem czy darmowe parkowanie w strefach płatnych to dla wielu kierowców korzyści, które przeważają szalę w codziennym, miejskim pośpiechu.

- **Presja biznesowa i ESG:** Firmy wymieniają floty, aby sprostać rygorystycznym celom redukcji śladu węglowego i budować wizerunek odpowiedzialnych środowiskowo. To właśnie sektor B2B odpowiada obecnie za znaczącą część rejestracji nowych pojazdów elektrycznych.

Zderzenie literatury naukowej z opiniami kierowców daje jasny obraz: sama technologia dojrzała, a koszty jej skalowania spadają (IEA, 2024), jednak barierą wciąż pozostaje początkowa cena i braki infrastrukturalne w punktach szybkiego ładowania. Kluczowym wyzwaniem nie jest już samo przekonywanie rynku do redukcji emisji spalin, ale czysto pragmatyczne udowodnienie konsumentom, że auto zeroemisyjne będzie równie wygodne i bezproblemowe w obsłudze, co ich obecny samochód benzynowy czy diesel.

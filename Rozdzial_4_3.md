# 4.3 Specyfikacja modelu

Zmienną objaśnianą jest udział EV w nowych rejestracjach. Może on przyjmować wartości tylko od 0 do 100%, a zwykła regresja liniowa mogłaby dać prognozy spoza tego przedziału. Dlatego udział przekształcono transformacją logitową:

$$\operatorname{logit}(p)=\ln\frac{p}{1-p},\qquad p=\frac{\text{udział EV w \%}}{100},$$

gdzie:\
$p$ – udział EV w nowych rejestracjach wyrażony jako ułamek (od 0 do 1),\
$\operatorname{logit}(p)$ – logit udziału EV,\
$\ln$ – logarytm naturalny.

Model szacuje wartość logitu, a prognozę przelicza z powrotem na udział funkcją odwrotną:

$$\hat{p}=\frac{1}{1+e^{-\hat{y}}},$$

gdzie:\
$\hat{p}$ – prognozowany udział EV w nowych rejestracjach (ułamek),\
$\hat{y}$ – prognozowana wartość logitu,\
$e$ – liczba Eulera (podstawa logarytmu naturalnego).

Dzięki temu prognozowany udział zawsze mieści się między 0 a 100%. Sama transformacja nie narzuca jednak kształtu krzywej w czasie, który zależy od przyszłych wartości zmiennych objaśniających.

Model wykorzystany w scenariuszach ma postać:

$$\operatorname{logit}(p_{it})=\beta_0+\beta_1\,PKB_{it}+\beta_2\ln(1+L_{it})+\alpha_i+\varepsilon_{it},$$

gdzie:\
$p_{it}$ – udział EV w nowych rejestracjach w państwie $i$ w roku $t$ (ułamek),\
$PKB_{it}$ – PKB per capita w PPS,\
$L_{it}$ – liczba publicznych punktów ładowania na 100 tys. mieszkańców,\
$\ln(1+L_{it})$ – logarytm naturalny z liczby punktów ładowania powiększonej o 1, dzięki czemu zmienna jest określona także dla państw bez punktów ładowania,\
$\beta_0$ – wyraz wolny,\
$\beta_1$, $\beta_2$ – współczynniki przy zmiennych objaśniających,\
$\alpha_i$ – efekt stały państwa $i$,\
$\varepsilon_{it}$ – składnik losowy,\
$i$ – państwo, $t$ – rok.

Efekty stałe $\alpha_i$ uwzględniają trwałe różnice między państwami, których nie opisują zmienne modelu, na przykład strukturę rynku motoryzacyjnego, preferencje konsumentów czy politykę krajową. Dzięki nim współczynniki $\beta$ wynikają ze zmian zachodzących w czasie w obrębie państw, a nie z samych różnic poziomu między nimi. Wybrano efekty stałe, a nie losowe, ponieważ te różnice są prawdopodobnie skorelowane ze zmiennymi objaśniającymi: państwa zamożniejsze mają zwykle także gęstszą sieć ładowania. W prognozie dla Polski wykorzystuje się jej własny efekt $\alpha_i$.

Model oszacowano metodą najmniejszych kwadratów (OLS) na zmiennej po transformacji logitowej, a efekty państw uwzględniono jako zmienne zero-jedynkowe (jedno państwo jest kategorią odniesienia). Błędy standardowe są odporne i klastrowane według państwa, co uwzględnia możliwą korelację obserwacji z tego samego kraju w kolejnych latach. Współczynniki należy czytać jako zależności warunkowe w panelu, a nie jako dowód wpływu przyczynowego.

Oprócz wariantu scenariuszowego oszacowano dwa modele porównawcze, które pozwalają sprawdzić, czy do równania warto włączyć relację kosztu EV do benzyny $K_{it}$ (tabela 4.3). Który wariant wybrano do prognozy i dlaczego, opisano w sekcji 4.4.

**Tabela 4.3.** Warianty modelu

| Wariant | Równanie | Rola |
|---|---|---|
| Podstawowy | logit(p) = β₀ + β₁·PKB + β₂·K + αᵢ | porównawczy |
| Rozszerzony | logit(p) = β₀ + β₁·PKB + β₂·K + β₃·ln(1 + L) + αᵢ | porównawczy |
| Scenariuszowy | logit(p) = β₀ + β₁·PKB + β₂·ln(1 + L) + αᵢ | podstawa prognoz |

Oznaczenia: K – relacja kosztu EV do benzyny, pozostałe symbole jak w równaniu modelu powyżej.

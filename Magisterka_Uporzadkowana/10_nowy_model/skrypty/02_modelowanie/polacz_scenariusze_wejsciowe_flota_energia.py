from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


KATALOG_PROJEKTU = Path(__file__).resolve().parents[2]
KATALOG_DANYCH = KATALOG_PROJEKTU / "dane_przetworzone"
KATALOG_WYNIKOW = KATALOG_PROJEKTU / "wyniki" / "wyniki_modelu"
KATALOG_WYKRESOW = KATALOG_PROJEKTU / "wyniki" / "wykresy"
PLIK_SCENARIUSZY_UDZIALU = (
    KATALOG_WYNIKOW / "prognoza_scenariusze_wejsciowe_ev_2026_2040.csv"
)
PLIK_FLOTY_CALKOWITEJ = (
    KATALOG_WYNIKOW / "prognoza_calkowitej_flota_samochodow_2025_2040.csv"
)
PLIK_SAMOCHODY = (
    KATALOG_DANYCH / "tabele_panelowe" / "tabela_samochody_panel.csv"
)
PLIK_ZALOZEN_ENERGII = (
    KATALOG_DANYCH / "scenariusze" / "zalozenia_zuzycia_energii_ev.csv"
)
PLIK_WYNIKOWY = (
    KATALOG_WYNIKOW
    / "prognoza_scenariusze_wejsciowe_flota_energia_ev_2025_2040.csv"
)
PLIK_WYKRESU = (
    KATALOG_WYKRESOW
    / "prognoza_scenariusze_wejsciowe_flota_energia_ev_2024_2040.png"
)
SCENARIUSZE = {
    "ostrozny": "Ostrożny",
    "bazowy": "Bazowy",
    "przyspieszony": "Przyspieszony",
}
KOLORY = {
    "ostrozny": "#d97706",
    "bazowy": "#176b87",
    "przyspieszony": "#15803d",
}


def main() -> None:
    udzialy = pd.read_csv(PLIK_SCENARIUSZY_UDZIALU)
    udzialy = udzialy.loc[udzialy["panstwo"] == "Polska"].copy()
    flota_calkowita = pd.read_csv(PLIK_FLOTY_CALKOWITEJ)
    flota_calkowita = flota_calkowita[
        [
            "rok",
            "szacowana_calkowita_flota_samochodow_osobowych",
            "szacowane_wszystkie_nowe_rejestracje",
        ]
    ]
    samochody = pd.read_csv(PLIK_SAMOCHODY)
    stan_ev_2025 = samochody.loc[
        (samochody["panstwo"] == "Polska") & (samochody["rok"] == 2025),
        "liczba_ev_we_flocie",
    ]
    if stan_ev_2025.empty:
        raise ValueError("Brak obserwowanej liczby EV we flocie w Polsce za 2025 r.")
    stan_ev_2025 = float(stan_ev_2025.iloc[0])

    flota_2025 = flota_calkowita.loc[flota_calkowita["rok"] == 2025]
    if flota_2025.empty:
        raise ValueError("Brak wspólnego punktu bazowego całkowitej floty za 2025 r.")
    flota_2025 = flota_2025.iloc[0]

    zalozenia = pd.read_csv(PLIK_ZALOZEN_ENERGII).set_index("parametr")["wartosc"]
    przebieg_roczny = float(zalozenia["przebieg_roczny_na_samochod"])
    zuzycie_na_100_km = float(zalozenia["zuzycie_energii_ev"])
    straty_ladowania = float(zalozenia["straty_ladowania"])
    energia_ev_rocznie_kwh = (
        przebieg_roczny / 100 * zuzycie_na_100_km * (1 + straty_ladowania)
    )

    rejestracje = flota_calkowita.set_index("rok")
    rekordy = []
    for scenariusz, etykieta in SCENARIUSZE.items():
        stan_ev = stan_ev_2025
        rekordy.append(
            {
                "rok": 2025,
                "scenariusz": scenariusz,
                "etykieta_scenariusza": etykieta,
                "szacowana_calkowita_flota_samochodow_osobowych": float(
                    flota_2025[
                        "szacowana_calkowita_flota_samochodow_osobowych"
                    ]
                ),
                "szacowane_wszystkie_nowe_rejestracje": float(
                    flota_2025["szacowane_wszystkie_nowe_rejestracje"]
                ),
                "prognozowany_udzial_ev_w_nowych_rejestracjach_procent": float(
                    samochody.loc[
                        (samochody["panstwo"] == "Polska")
                        & (samochody["rok"] == 2025),
                        "procent_ev_w_nowych_rejestracjach",
                    ].iloc[0]
                ),
                "szacowane_nowe_ev": np.nan,
                "szacowana_flota_ev": stan_ev,
                "udzial_ev_we_flocie_procent": (
                    stan_ev
                    / float(
                        flota_2025[
                            "szacowana_calkowita_flota_samochodow_osobowych"
                        ]
                    )
                    * 100
                ),
                "energia_na_ev_kwh_rocznie": energia_ev_rocznie_kwh,
                "szacowane_zuzycie_energii_ev_twh_rocznie": (
                    stan_ev * energia_ev_rocznie_kwh / 1_000_000_000
                ),
                "metoda_flota_ev": "kumulacja_bez_wycofan",
            }
        )

        przyszle_udzialy = udzialy.loc[
            (udzialy["scenariusz"] == scenariusz)
            & udzialy["rok"].between(2026, 2040)
        ].sort_values("rok")
        for _, wiersz in przyszle_udzialy.iterrows():
            rok = int(wiersz["rok"])
            nowe_rejestracje = float(
                rejestracje.loc[rok, "szacowane_wszystkie_nowe_rejestracje"]
            )
            nowe_ev = (
                nowe_rejestracje
                * float(wiersz["prognozowany_udzial_ev_procent"])
                / 100
            )
            stan_ev += nowe_ev
            flota_rok = float(
                rejestracje.loc[
                    rok, "szacowana_calkowita_flota_samochodow_osobowych"
                ]
            )
            rekordy.append(
                {
                    "rok": rok,
                    "scenariusz": scenariusz,
                    "etykieta_scenariusza": etykieta,
                    "szacowana_calkowita_flota_samochodow_osobowych": flota_rok,
                    "szacowane_wszystkie_nowe_rejestracje": nowe_rejestracje,
                    "prognozowany_udzial_ev_w_nowych_rejestracjach_procent": float(
                        wiersz["prognozowany_udzial_ev_procent"]
                    ),
                    "szacowane_nowe_ev": nowe_ev,
                    "szacowana_flota_ev": stan_ev,
                    "udzial_ev_we_flocie_procent": stan_ev / flota_rok * 100,
                    "energia_na_ev_kwh_rocznie": energia_ev_rocznie_kwh,
                    "szacowane_zuzycie_energii_ev_twh_rocznie": (
                        stan_ev * energia_ev_rocznie_kwh / 1_000_000_000
                    ),
                    "metoda_flota_ev": "kumulacja_bez_wycofan",
                }
            )

    wynik = pd.DataFrame(rekordy).sort_values(["scenariusz", "rok"])
    KATALOG_WYNIKOW.mkdir(parents=True, exist_ok=True)
    KATALOG_WYKRESOW.mkdir(parents=True, exist_ok=True)
    wynik.to_csv(PLIK_WYNIKOWY, index=False, encoding="utf-8-sig")

    fig, axes = plt.subplots(3, 1, figsize=(12, 12), sharex=True)
    historia_floty = flota_calkowita.loc[flota_calkowita["rok"] == 2024]
    for ax in axes:
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.grid(axis="y", linestyle=":", alpha=0.55)
        ax.axvline(2025, color="#6b7280", linestyle="--", linewidth=1.2)

    os_calkowita = flota_calkowita[
        flota_calkowita["rok"].between(2024, 2040)
    ]
    axes[0].plot(
        os_calkowita["rok"],
        os_calkowita["szacowana_calkowita_flota_samochodow_osobowych"] / 1_000_000,
        "o-",
        color="#374151",
        linewidth=2.5,
    )
    axes[0].set_title("Całkowita flota samochodów osobowych")
    axes[0].set_ylabel("Miliony samochodów")

    for scenariusz, etykieta in SCENARIUSZE.items():
        grupa = wynik.loc[wynik["scenariusz"] == scenariusz]
        axes[1].plot(
            grupa["rok"],
            grupa["szacowana_flota_ev"] / 1_000_000,
            "o-",
            color=KOLORY[scenariusz],
            linewidth=2.4,
            label=etykieta,
        )
        axes[2].plot(
            grupa["rok"],
            grupa["szacowane_zuzycie_energii_ev_twh_rocznie"],
            "o-",
            color=KOLORY[scenariusz],
            linewidth=2.4,
            label=etykieta,
        )
    axes[1].set_title("Szacowana liczba EV we flocie")
    axes[1].set_ylabel("Miliony EV")
    axes[1].legend(loc="upper left", ncol=3)
    axes[2].set_title("Szacowane roczne zużycie energii przez flotę EV")
    axes[2].set_ylabel("TWh rocznie")
    axes[2].set_xlabel("Rok")
    axes[2].legend(loc="upper left", ncol=3)
    axes[2].set_xticks(range(2024, 2041, 2))
    axes[2].set_xlim(2024, 2040.5)
    fig.suptitle("Flota samochodów i zapotrzebowanie energetyczne EV w Polsce")
    fig.tight_layout()
    fig.savefig(PLIK_WYKRESU, dpi=220)
    plt.close(fig)

    print(f"Zapisano tabelę: {PLIK_WYNIKOWY}")
    print(f"Zapisano wykres: {PLIK_WYKRESU}")
    print(f"Flota EV w 2025 r.: {stan_ev_2025:,.0f}")
    print(f"Energia na EV rocznie: {energia_ev_rocznie_kwh:,.0f} kWh")
    print(
        wynik[wynik["rok"].isin([2025, 2026, 2030, 2035, 2040])]
        [[
            "rok",
            "scenariusz",
            "szacowana_calkowita_flota_samochodow_osobowych",
            "szacowana_flota_ev",
            "udzial_ev_we_flocie_procent",
            "szacowane_zuzycie_energii_ev_twh_rocznie",
        ]]
        .to_string(index=False)
    )


if __name__ == "__main__":
    main()

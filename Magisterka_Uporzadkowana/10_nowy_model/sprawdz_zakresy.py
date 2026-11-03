import pandas as pd

panel = pd.read_csv('dane_przetworzone/panele_analityczne/panel_analityczny_podstawowy.csv')
zmienne = ['procent_ev_w_nowych_rejestracjach', 'pkb_per_capita_pps', 'relacja_kosztu_ev_do_benzyny']

panel_clean = panel.dropna(subset=zmienne)

print('Zakresy dla każdej zmiennej (bez NaN):')
print(f'EV%: {panel_clean["procent_ev_w_nowych_rejestracjach"].min():.2f} - {panel_clean["procent_ev_w_nowych_rejestracjach"].max():.2f}')
print(f'PKB: {panel_clean["pkb_per_capita_pps"].min():.0f} - {panel_clean["pkb_per_capita_pps"].max():.0f}')
print(f'Relacja: {panel_clean["relacja_kosztu_ev_do_benzyny"].min():.2f} - {panel_clean["relacja_kosztu_ev_do_benzyny"].max():.2f}')
print(f'\nPierwszy rok: {panel_clean["rok"].min()}, Ostatni rok: {panel_clean["rok"].max()}')
print(f'Liczba obserwacji: {len(panel_clean)}')

# Policz braki dla każdego roku
braki_rok = panel.groupby('rok')[zmienne].apply(lambda x: x.isna().sum())
print('\n\nBraki danych po roku:')
print(braki_rok.sum(axis=1))

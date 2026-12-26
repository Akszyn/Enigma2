# Wtyczki do dekodera Enigma2

[English version](README.en.md)

Proste opisy dodatków do dekodera telewizyjnego z systemem Enigma2 (np. OpenATV). Każdy opis wyjaśnia zwykłymi słowami, co dany dodatek robi i jak go włączyć u siebie.

| Dodatek | Do czego służy |
|---|---|
| [PolishDVBT2EPGPlus](plugins/polishdvbt2epgplus.md) | Lista polskich kanałów DVB-T2 dla programu EPG+ (epg.ovh), do wtyczki EPGImport — to nie wtyczka, tylko pliki z listą kanałów |
| [Tailscale](plugins/tailscale.md) | Pozwala połączyć się z dekoderem z telefonu także poza domem, w bezpieczny sposób |
| [NightDarkStandby](plugins/nightdarkstandby.md) | Nocą wyłącza świecący wyświetlacz i diodę dekodera w trybie czuwania |
| [DecoderMonitoring](plugins/decodemonitoring.md) | Pokazuje w Home Assistant (przez MQTT), jak obciążony i ciepły jest dekoder |

Pliki potrzebne do samodzielnej instalacji są w katalogu `source/`, a gotowe pakiety do wgrania na dekoder w katalogu `packages/`.

## Warto wiedzieć

- Nowy dodatek najlepiej najpierw sprawdzić na osobnym systemie dekodera, jeśli dekoder ma taką możliwość (MultiBoot).
- Wgranie całego nowego systemu dekodera kasuje dodatki i ich ustawienia. Zwykła aktualizacja dodatków tego nie robi.
- Haseł nie wpisuj do plików w internecie. Hasło ma zostać tylko na dekoderze.
- Tailscale aktualizuj tylko z listy dodatków OpenATV, nie z przycisku aktualizacji w panelu Tailscale.

## Licencja

[MIT](LICENSE) — wtyczki wolno używać i zmieniać, bez gwarancji.

# Wtyczki do dekodera Enigma2

Proste opisy dodatków do dekodera telewizyjnego z systemem Enigma2 (np. OpenATV). Każdy opis wyjaśnia zwykłymi słowami, co dany dodatek robi i jak go włączyć u siebie.

| Dodatek | Do czego służy |
|---|---|
| [EPGImport](wtyczki/epgimport.md) | Pobiera program telewizyjny z internetu, żeby dekoder pokazywał, co leci teraz i później |
| [Tailscale](wtyczki/tailscale.md) | Pozwala połączyć się z dekoderem z telefonu także poza domem, w bezpieczny sposób |
| [NighttimeDisplay](wtyczki/nighttime-display.md) | Nocą wyłącza świecący wyświetlacz i diodę dekodera w trybie czuwania |
| [dekoder-monitor](wtyczki/dekoder-monitor.md) | Pokazuje w Home Assistant, jak obciążony i ciepły jest dekoder |
| [MyMetrixLite](wtyczki/mymetrixlite.md) | Zmienia wygląd menu dekodera: kolory, napisy i układ ekranu |

Pliki potrzebne do samodzielnej instalacji są w katalogu `zrodla/`, a gotowe pakiety do wgrania na dekoder w katalogu `pakiety/`.

## Warto wiedzieć

- Nowy dodatek najlepiej najpierw sprawdzić na osobnym systemie dekodera, jeśli dekoder ma taką możliwość (MultiBoot).
- Wgranie całego nowego systemu dekodera kasuje dodatki i ich ustawienia. Zwykła aktualizacja dodatków tego nie robi.
- Haseł nie wpisuj do plików w internecie. Hasło ma zostać tylko na dekoderze.

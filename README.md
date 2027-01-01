# Wtyczki do dekodera Enigma2 / OpenATV — przyciemnianie wyświetlacza nocą, EPG DVB-T2, monitorowanie i sterowanie dekoderem

[English version](README.en.md)

Wtyczki i dodatki do dekodera Enigma2: gaszenie wyświetlacza i diody LED nocą w czuwaniu według harmonogramu zachód–wschód słońca, z ograniczeniem 17:00–9:00 (NightDarkStandby), lista kanałów DVB-T2 dla EPG+ z piconami (PolishDVBT2EPGPlus), monitorowanie temperatury i obciążenia dekodera w Home Assistant przez MQTT i HACS (DecoderMonitoring) oraz sterowanie dekoderem z Home Assistant (DecoderControl). Proste opisy dodatków do dekodera telewizyjnego z systemem Enigma2 (np. OpenATV). Każdy opis wyjaśnia zwykłymi słowami, co dany dodatek robi i jak go włączyć u siebie.

| Dodatek | Do czego służy |
|---|---|
| [PolishDVBT2EPGPlus](plugins/polishdvbt2epgplus.md) | Lista polskich kanałów DVB-T2 dla programu EPG+ (epg.ovh), do wtyczki EPGImport — to nie wtyczka, tylko pliki z listą kanałów |
| [NightDarkStandby](plugins/nightdarkstandby.md) | Nocą wyłącza świecący wyświetlacz i diodę dekodera w trybie czuwania |
| [DecoderMonitoring](plugins/decodermonitoring.md) | Pokazuje w Home Assistant, jak obciążony i ciepły jest dekoder — podzespoły przez [HACS](docs/hacs.md), sygnał anteny/MUX i TV przez MQTT |
| DecoderControl | Sterowanie dekoderem z Home Assistant: przyciski restart GUI, restart dekodera, przełączenie slotu i obraz bieżącego kanału jako kamera (osobna wtyczka od monitoringu) |

Pliki potrzebne do samodzielnej instalacji są w katalogu `source/`, a gotowe pakiety do wgrania na dekoder w katalogu `packages/`.

## Dodaj do Home Assistant jednym kliknięciem

Integracja **Enigma2 Monitor & Control** (monitoring + sterowanie) przez HACS:

[![Otwórz repozytorium w HACS](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=Akszyn&repository=Enigma2&category=integration)

Po pobraniu integracji i restarcie Home Assistant dodaj ją z adresem dekodera:

[![Dodaj integrację](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=decodermonitoring)

Gotowe automatyzacje (blueprinty):

- Alert anteny — powiadomienie, gdy SNR spada poniżej progu albo BER jest większy od zera przez ustawiony czas:
  [![Importuj blueprint alertu anteny](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fraw.githubusercontent.com%2FAkszyn%2FEnigma2%2Fmain%2Fblueprints%2Fautomation%2Fdecodermonitoring%2Fantenna_alert.yaml)
- Powiadomienie o aktualizacji OpenATV/pakietów na dekoderze:
  [![Importuj blueprint powiadomienia o aktualizacji](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fraw.githubusercontent.com%2FAkszyn%2FEnigma2%2Fmain%2Fblueprints%2Fautomation%2Fdecodermonitoring%2Fupdate_notify.yaml)

Szczegóły integracji i podział danych między HACS a MQTT: [docs/hacs.md](docs/hacs.md).

## Warto wiedzieć

- Nowy dodatek najlepiej najpierw sprawdzić na osobnym systemie dekodera, jeśli dekoder ma taką możliwość (MultiBoot).
- Wgranie całego nowego systemu dekodera kasuje dodatki i ich ustawienia. Zwykła aktualizacja dodatków tego nie robi.
- Haseł nie wpisuj do plików w internecie. Hasło ma zostać tylko na dekoderze.

## Licencja

[MIT](LICENSE) — wtyczki wolno używać i zmieniać, bez gwarancji.

## Instalacja z feeda

Wszystkie pakiety można też zainstalować z własnego feeda opkg — po dodaniu go wtyczki pojawiają się w menu instalacji wtyczek OpenATV, a aktualizacje przychodzą z aktualizacją systemu. Instrukcja: [feed/README.md](feed/README.md).

## Słowa kluczowe

Enigma2, OpenATV, OpenPLi, OpenViX, dekoder, tuner, odbiornik telewizyjny, wtyczka, plugin, dodatek, rozszerzenie, Octagon SF8008, SF8008 Supreme, przyciemnianie wyświetlacza, gaszenie wyświetlacza nocą, dioda LED w czuwaniu, tryb nocny, ciemne czuwanie, zachód słońca, wschód słońca, jasność wyświetlacza, front panel, EPG, program telewizyjny, przewodnik programów, EPGImport, epg.ovh, EPG+, lista kanałów, DVB-T2, telewizja naziemna, MUX, multipleks, picony, logo kanałów, Home Assistant, HACS, integracja Home Assistant, MQTT, Mosquitto, monitorowanie dekodera, sterowanie dekoderem, temperatura procesora, obciążenie CPU, pamięć RAM, dysk, Grafana, InfluxDB, pakiet ipk, instalacja wtyczki, Samba, OpenWebif.

# Wtyczki Enigma2 / OpenATV + integracja Home Assistant

[English version](README.en.md)

[![Otwórz repozytorium w Katalogu społeczności](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=Akszyn&repository=Enigma2&category=integration)
[![Dodaj integrację](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=enigma2_monitor_control)

Dodatki do dekodera telewizyjnego z systemem Enigma2 (np. OpenATV), testowane na Octagonie SF8008. Każdy opis wyjaśnia zwykłymi słowami, co dodatek robi i jak go włączyć u siebie.

## Dodatki

| Dodatek | Do czego służy |
|---|---|
| [DecoderMonitoring 3.0](plugins/decodermonitoring.md) | **Monitoring dekodera w Home Assistant** — obciążenie, temperatura, pamięć i dysk przez integrację Enigma2 Monitor & Control (Katalog społeczności / Marketplace); sygnał anteny/MUX i TV przez MQTT; analiza multipleksów DVB-T2 |
| [DecoderControl 1.0](plugins/decodercontrol.md) | **Sterowanie dekoderem z Home Assistant** — przyciski restart GUI, restart dekodera, przełączenie slotu; obraz bieżącego kanału jako kamera. Osobna wtyczka od monitoringu |
| [NightDarkStandby](plugins/nightdarkstandby.md) | **Nocne gaszenie wyświetlacza i diody LED** w czuwaniu, według harmonogramu zachód–wschód słońca z ograniczeniem 17:00–9:00 |
| [PolishDVBT2EPGPlus](plugins/polishdvbt2epgplus.md) | **Lista polskich kanałów DVB-T2 dla EPG+** (epg.ovh) z piconami, do wtyczki EPGImport — to nie wtyczka, tylko pliki z listą kanałów |

## Home Assistant jednym kliknięciem

Integracja **Enigma2 Monitor & Control** 1.0.0 (domena `enigma2_monitor_control`) łączy monitoring (DecoderMonitoring 3.0, port 8088) i sterowanie (DecoderControl 1.0, port 8089) w jednym urządzeniu Home Assistant. Instaluje się ją z Katalogu społeczności (Marketplace).

1. Dodaj repozytorium do Katalogu społeczności (Marketplace): [![Otwórz repozytorium w Katalogu społeczności](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=Akszyn&repository=Enigma2&category=integration)
2. Pobierz integrację i zrestartuj Home Assistant.
3. Dodaj integrację z adresem dekodera: [![Dodaj integrację](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=enigma2_monitor_control)

Gotowe automatyzacje (blueprinty):

| Blueprint | Działanie | Import |
|---|---|---|
| Alert anteny | Powiadomienie, gdy SNR spada poniżej progu albo BER jest większy od zera przez ustawiony czas | [![Importuj](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fraw.githubusercontent.com%2FAkszyn%2FEnigma2%2Fmain%2Fblueprints%2Fautomation%2Fdecodermonitoring%2Fantenna_alert.yaml) |
| Powiadomienie o aktualizacji | Powiadomienie, gdy na dekoderze czeka aktualizacja OpenATV/pakietów | [![Importuj](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fraw.githubusercontent.com%2FAkszyn%2FEnigma2%2Fmain%2Fblueprints%2Fautomation%2Fdecodermonitoring%2Fupdate_notify.yaml) |

Szczegóły integracji i podział danych między integracją a MQTT: [docs/home-assistant.md](docs/home-assistant.md). Uwaga: wersja 1.0.0 ma nową domenę `enigma2_monitor_control` — starą integrację (domena `decodermonitoring`) trzeba usunąć i dodać Enigma2 Monitor & Control od nowa.

## Instalacja na dekoderze

Najprościej z własnego feeda opkg — po dodaniu go wtyczki pojawiają się w menu instalacji wtyczek OpenATV, a aktualizacje przychodzą z aktualizacją systemu. Instrukcja: [feed/README.md](feed/README.md).

Gotowe pakiety `.ipk` do ręcznego wgrania są w katalogu [`packages/`](packages/), a pliki źródłowe do samodzielnej instalacji w [`source/`](source/).

## Warto wiedzieć

- Nowy dodatek najlepiej najpierw sprawdzić na osobnym systemie dekodera, jeśli dekoder ma taką możliwość (MultiBoot).
- Wgranie całego nowego systemu dekodera kasuje dodatki i ich ustawienia. Zwykła aktualizacja dodatków tego nie robi.
- Haseł nie wpisuj do plików w internecie. Hasło ma zostać tylko na dekoderze.

## Licencja

[MIT](LICENSE) — wtyczki wolno używać i zmieniać, bez gwarancji.

## Słowa kluczowe

Enigma2, OpenATV, OpenPLi, OpenViX, dekoder, tuner, odbiornik telewizyjny, wtyczka, plugin, dodatek, rozszerzenie, Octagon SF8008, SF8008 Supreme, przyciemnianie wyświetlacza, gaszenie wyświetlacza nocą, dioda LED w czuwaniu, tryb nocny, ciemne czuwanie, zachód słońca, wschód słońca, jasność wyświetlacza, front panel, EPG, program telewizyjny, przewodnik programów, EPGImport, epg.ovh, EPG+, lista kanałów, DVB-T2, telewizja naziemna, MUX, multipleks, picony, logo kanałów, Home Assistant, Katalog społeczności, Marketplace, HACS, integracja Home Assistant, Enigma2 Monitor & Control, MQTT, Mosquitto, monitorowanie dekodera, sterowanie dekoderem, temperatura procesora, obciążenie CPU, pamięć RAM, dysk, Grafana, InfluxDB, pakiet ipk, instalacja wtyczki, Samba, OpenWebif.

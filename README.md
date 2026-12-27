# Wtyczki do dekodera Enigma2 / OpenATV — przyciemnianie wyświetlacza nocą, EPG DVB-T2, monitorowanie dekodera

[English version](README.en.md)

Wtyczki i dodatki do dekodera Enigma2: gaszenie wyświetlacza i diody LED nocą w czuwaniu według harmonogramu zachód–wschód słońca, z ograniczeniem 17:00–7:00 (NightDarkStandby), lista kanałów DVB-T2 dla EPG+ z piconami (PolishDVBT2EPGPlus) oraz monitorowanie temperatury i obciążenia dekodera w Home Assistant przez MQTT (DecoderMonitoring). Proste opisy dodatków do dekodera telewizyjnego z systemem Enigma2 (np. OpenATV). Każdy opis wyjaśnia zwykłymi słowami, co dany dodatek robi i jak go włączyć u siebie.

| Dodatek | Do czego służy |
|---|---|
| [PolishDVBT2EPGPlus](plugins/polishdvbt2epgplus.md) | Lista polskich kanałów DVB-T2 dla programu EPG+ (epg.ovh), do wtyczki EPGImport — to nie wtyczka, tylko pliki z listą kanałów |
| [NightDarkStandby](plugins/nightdarkstandby.md) | Nocą wyłącza świecący wyświetlacz i diodę dekodera w trybie czuwania |
| [DecoderMonitoring](plugins/decodermonitoring.md) | Pokazuje w Home Assistant (przez MQTT), jak obciążony i ciepły jest dekoder |

Pliki potrzebne do samodzielnej instalacji są w katalogu `source/`, a gotowe pakiety do wgrania na dekoder w katalogu `packages/`.

## Warto wiedzieć

- Nowy dodatek najlepiej najpierw sprawdzić na osobnym systemie dekodera, jeśli dekoder ma taką możliwość (MultiBoot).
- Wgranie całego nowego systemu dekodera kasuje dodatki i ich ustawienia. Zwykła aktualizacja dodatków tego nie robi.
- Haseł nie wpisuj do plików w internecie. Hasło ma zostać tylko na dekoderze.

## Licencja

[MIT](LICENSE) — wtyczki wolno używać i zmieniać, bez gwarancji.

## Instalacja z feeda

Wszystkie pakiety można też zainstalować z własnego feeda opkg — po dodaniu go wtyczki pojawiają się w menu instalacji wtyczek OpenATV, a aktualizacje przychodzą z aktualizacją systemu. Instrukcja: [feed/README.md](feed/README.md).

## Słowa kluczowe

Enigma2, OpenATV, OpenPLi, OpenViX, dekoder, tuner, odbiornik telewizyjny, wtyczka, plugin, dodatek, rozszerzenie, Octagon SF8008, SF8008 Supreme, przyciemnianie wyświetlacza, gaszenie wyświetlacza nocą, dioda LED w czuwaniu, tryb nocny, ciemne czuwanie, zachód słońca, wschód słońca, jasność wyświetlacza, front panel, EPG, program telewizyjny, przewodnik programów, EPGImport, epg.ovh, EPG+, lista kanałów, DVB-T2, telewizja naziemna, MUX, multipleks, picony, logo kanałów, Home Assistant, MQTT, Mosquitto, monitorowanie dekodera, temperatura procesora, obciążenie CPU, pamięć RAM, dysk, Grafana, InfluxDB, pakiet ipk, instalacja wtyczki, Samba, OpenWebif.

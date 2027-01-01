# Enigma2 Monitor & Control w Home Assistant przez HACS

Dodaj jednym kliknięciem:

[![Otwórz repozytorium w HACS](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=Akszyn&repository=Enigma2&category=integration)

[![Dodaj integrację](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=decodermonitoring)

Integracja DecoderMonitoring pokazuje w Home Assistant stan podzespołów
dekodera Enigma2 / OpenATV: obciążenie i temperaturę CPU, pamięć RAM
i swap, dyski i pendrive, sieć, wersję OpenATV, slot, czas pracy
i informację o dostępnych aktualizacjach. Razem 29 czujników; część
jest domyślnie wyłączona i można ją włączyć w ustawieniach urządzenia.

Home Assistant co minutę pobiera odczyty z wtyczki DecoderMonitoring
na dekoderze (plik `status.json` po HTTP w sieci lokalnej). Nie trzeba
do tego brokera MQTT.

## Co idzie przez HACS, a co przez MQTT

DecoderMonitoring ma dwie drogi komunikacji i każda robi to, w czym
jest lepsza:

- **HACS (ta integracja)** — podzespoły dekodera: system, dyski,
  aktualizacje, sieć. To dane stanu, więc odpytywanie co minutę
  w zupełności wystarcza.
- **MQTT (wtyczka na dekoderze)** — antena i telewizja: sygnał tunera
  DVB-T2 (SNR/AGC/BER, lock), odczyty per multipleks MUX z analizy
  sygnału, aktualny kanał i program, czuwanie, nagrywanie. To
  zdarzenia, więc dekoder wysyła je od razu, z historią do wykresów
  (np. InfluxDB i Grafana).

Bez MQTT integracja HACS działa, ale nie ma analizy sygnału MUX ani
czujników TV — te istnieją tylko w drodze MQTT. Opis wtyczki
i konfiguracji MQTT: [plugins/decodermonitoring.md](../plugins/decodermonitoring.md).
Encje z obu dróg lądują na jednym urządzeniu w Home Assistant.

## Wymagania

- Dekoder Enigma2 z OpenATV i wtyczką DecoderMonitoring z włączonym
  serwerem statusu HTTP (`http_enabled`, port domyślnie 8088).
  Wtyczkę zainstalujesz z feeda opkg albo ręcznie — instrukcja
  w opisie wtyczki powyżej.
- Home Assistant z zainstalowanym HACS.
- Home Assistant i dekoder w tej samej sieci lokalnej.

## Instalacja (szybkie dodanie repozytorium)

1. W Home Assistant otwórz **HACS**.
2. Menu (trzy kropki) → **Custom repositories**
   (repozytoria niestandardowe).
3. Wklej adres repozytorium: `https://github.com/Akszyn/Enigma2`
4. Kategoria: **Integration** (integracja). Potwierdź **Add**.
5. Na liście HACS znajdź **Enigma2 Monitor & Control** i wybierz
   **Download** (pobierz).
6. Zrestartuj Home Assistant.
7. **Ustawienia → Urządzenia i usługi → Dodaj integrację →
   DecoderMonitoring** i podaj adres dekodera
   (`<adres-IP-dekodera>`) oraz port (domyślnie 8088).

Po dodaniu urządzenie dekodera pojawi się z czujnikami w sekcjach
Sensory i Diagnostyka. Gdy dekoder jest wyłączony albo nie odpowiada,
encje pokazują się jako niedostępne.

## English

DecoderMonitoring for Home Assistant (HACS): Enigma2 / OpenATV receiver
hardware sensors — CPU load and temperature, RAM and swap, disks,
network, OpenATV version, image slot, uptime and update availability
(29 sensors). Home Assistant polls the DecoderMonitoring plugin on the
receiver (`status.json` over HTTP on the local network) once a minute;
no MQTT broker is needed for this part.

Antenna/MUX signal data (DVB-T2 SNR/AGC/BER, per-multiplex readings)
and TV state (channel, programme, standby, recording) stay on MQTT,
pushed by the receiver plugin for history and graphs. Without MQTT the
HACS integration still works, but there is no MUX signal analysis.

Install: HACS → Custom repositories → add
`https://github.com/Akszyn/Enigma2` as category **Integration** →
download **DecoderMonitoring** → restart Home Assistant → Settings →
Devices & services → Add integration → DecoderMonitoring → enter the
receiver address (`<receiver-IP-address>`) and port (default 8088).
Requires the DecoderMonitoring plugin on the receiver with its HTTP
status server enabled.

# Enigma2 Monitor & Control w Home Assistant (Katalog społeczności / Marketplace)

Dodaj jednym kliknięciem:

[![Otwórz repozytorium w Katalogu społeczności](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=Akszyn&repository=Enigma2&category=integration)

[![Dodaj integrację](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=enigma2_monitor_control)

Integracja **Enigma2 Monitor & Control** (domena
`enigma2_monitor_control`) pokazuje w Home Assistant stan podzespołów
dekodera Enigma2 / OpenATV i pozwala nim sterować — wszystko na jednym
urządzeniu:

- **Monitoring** — obciążenie i temperatura CPU, pamięć RAM i swap,
  dyski i pendrive, sieć, ping do routera, wersja OpenATV, slot
  obrazu, czas pracy i informacja o dostępnych aktualizacjach.
  Razem 29 czujników; część (m.in. adres IP i prędkość łącza LAN)
  jest domyślnie wyłączona i można ją włączyć w ustawieniach
  urządzenia.
- **Sterowanie** — przyciski: restart GUI, restart dekodera,
  przełączenie na slot 1 / slot 2, lista wyboru slotu obrazu oraz
  kamera z obrazem bieżącego kanału (stream albo zrzut ekranu,
  zależnie od ustawień wtyczki DecoderControl).

Home Assistant co minutę pobiera odczyty z wtyczki **DecoderMonitoring
3.0** na dekoderze (plik `status.json` po HTTP w sieci lokalnej, port
8088). Sterowanie i obraz idą przez osobną wtyczkę **DecoderControl
1.0** (port 8089) — bez niej działają same czujniki, a przyciski,
lista slotu i kamera pokazują się jako niedostępne. Do tego toru nie
trzeba brokera MQTT. Dekoder z DecoderMonitoring ogłasza się w sieci
lokalnej (zeroconf), więc Home Assistant może go wykryć sam
i zaproponować dodanie.

## Co idzie przez tę integrację, a co przez MQTT

DecoderMonitoring ma dwie drogi komunikacji i każda robi to, w czym
jest lepsza:

- **Ta integracja (Katalog społeczności / Marketplace)** — podzespoły
  dekodera: system, dyski, aktualizacje, sieć. To dane stanu, więc
  odpytywanie co minutę w zupełności wystarcza.
- **MQTT (wtyczka na dekoderze)** — antena i telewizja: sygnał tunera
  DVB-T2 (SNR/AGC/BER, lock), odczyty per multipleks MUX z analizy
  sygnału, aktualny kanał i program, czuwanie, nagrywanie. To
  zdarzenia, więc dekoder wysyła je od razu, z historią do wykresów
  (np. InfluxDB i Grafana).

Bez MQTT integracja działa, ale nie ma analizy sygnału MUX ani
czujników TV — te istnieją tylko w drodze MQTT. Opis wtyczek
i konfiguracji MQTT: [plugins/decodermonitoring.md](../plugins/decodermonitoring.md)
oraz [plugins/decodercontrol.md](../plugins/decodercontrol.md).
Encje z obu dróg lądują na jednym urządzeniu w Home Assistant.

## Wymagania

- Dekoder Enigma2 z OpenATV i wtyczką **DecoderMonitoring 3.0**
  z włączonym serwerem statusu HTTP (`http_enabled`, port domyślnie
  8088).
- Do sterowania i obrazu dodatkowo wtyczka **DecoderControl 1.0**
  (port 8089).
- Wtyczki zainstalujesz z feeda opkg albo ręcznie — instrukcje
  w opisach wtyczek powyżej.
- Home Assistant z Katalogiem społeczności (Marketplace).
- Home Assistant i dekoder w tej samej sieci lokalnej.

## Instalacja (szybkie dodanie repozytorium)

1. W Home Assistant otwórz **Katalog społeczności** (Marketplace).
2. Menu (trzy kropki) → **Repozytoria niestandardowe**
   (Custom repositories).
3. Wklej adres repozytorium: `https://github.com/Akszyn/Enigma2`
4. Kategoria: **Integration** (integracja). Potwierdź **Dodaj**.
5. Na liście znajdź **Enigma2 Monitor & Control** i wybierz
   **Pobierz** (Download).
6. Zrestartuj Home Assistant.
7. **Ustawienia → Urządzenia i usługi → Dodaj integrację →
   Enigma2 Monitor & Control** i podaj adres dekodera
   (`<adres-IP-dekodera>`) oraz port (domyślnie 8088). Jeśli dekoder
   zostanie wykryty w sieci sam, wystarczy potwierdzić dodanie.

Po dodaniu urządzenie dekodera pojawi się z czujnikami w sekcjach
Sensory i Diagnostyka oraz przyciskami sterowania, listą slotu
i kamerą. Gdy dekoder jest wyłączony albo nie odpowiada, encje
pokazują się jako niedostępne.

## Przejście ze starej wersji (domena `decodermonitoring`)

Wersja 1.0.0 to czysty start pod nową nazwą i domeną
`enigma2_monitor_control`. Starej integracji (wydania 0.1.x
i 0.2.0-beta, domena `decodermonitoring`) nie da się zaktualizować
w miejscu — po pobraniu wersji 1.0.0 i restarcie Home Assistant
trzeba:

1. usunąć starą integrację **DecoderMonitoring / Enigma2 Monitor &
   Control** w **Ustawienia → Urządzenia i usługi**,
2. dodać integrację **Enigma2 Monitor & Control** od nowa (krok 7
   powyżej).

Encje powstaną od nowa, więc automatyzacje i karty odwołujące się do
starych encji trzeba będzie wskazać na nowe.

## English

**Enigma2 Monitor & Control** (domain `enigma2_monitor_control`) for
Home Assistant, installed from the community catalog (Marketplace):
Enigma2 / OpenATV receiver hardware sensors — CPU load and
temperature, RAM and swap, disks, network, gateway ping, OpenATV
version, image slot, uptime and update availability (29 sensors) —
plus control buttons (restart GUI, reboot, switch slot 1/2), an image
slot selector and a camera with the current channel picture.

Home Assistant polls the **DecoderMonitoring 3.0** plugin on the
receiver (`status.json` over HTTP on the local network, port 8088)
once a minute; control and camera go through the separate
**DecoderControl 1.0** plugin (port 8089) and are simply unavailable
without it. No MQTT broker is needed for this part. The receiver
announces itself on the local network (zeroconf), so Home Assistant
may discover it automatically.

Antenna/MUX signal data (DVB-T2 SNR/AGC/BER, per-multiplex readings)
and TV state (channel, programme, standby, recording) stay on MQTT,
pushed by the receiver plugin for history and graphs. Without MQTT
the integration still works, but there is no MUX signal analysis.

Install: community catalog (Marketplace) → Custom repositories → add
`https://github.com/Akszyn/Enigma2` as category **Integration** →
download **Enigma2 Monitor & Control** → restart Home Assistant →
Settings → Devices & services → Add integration → Enigma2 Monitor &
Control → enter the receiver address (`<receiver-IP-address>`) and
port (default 8088). Requires the DecoderMonitoring plugin on the
receiver with its HTTP status server enabled; DecoderControl is
additionally required for the buttons, slot selector and camera.

Upgrading from the old `decodermonitoring` domain (0.1.x /
0.2.0-beta releases): version 1.0.0 is a clean start under the new
domain, so remove the old integration entry and add **Enigma2 Monitor
& Control** again from scratch; entities are recreated.

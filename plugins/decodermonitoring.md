# DecoderMonitoring 3.0 — monitorowanie dekodera w Home Assistant (Enigma2 Monitor & Control + MQTT, analiza MUX)

## Co to robi

Jeśli masz w domu Home Assistant, ten dodatek pokazuje w nim, jak pracuje dekoder:

- jak mocno jest obciążony i z jaką częstotliwością pracuje procesor,
- jak ciepły jest w środku,
- ile pamięci RAM i swap oraz miejsca na dysku i pendrivie mu zostało,
- jaka jest jakość sygnału tunera (SNR, AGC, BER) i czy tuner ma lock,
- jaka wersja OpenATV działa i z którego slotu,
- jak długo działa bez wyłączania.

Podzespoły idą do Home Assistant integracją **Enigma2 Monitor & Control** (dekoder udostępnia je pod adresem `http://<adres-IP-dekodera>:8088/status.json`, a integracja sama wykrywa dekoder w sieci — autowykrywanie zeroconf), a sygnał anteny/MUX i czujniki TV przez **MQTT** (np. Mosquitto w Home Assistant); odświeżanie co minutę, więc można z nich robić wykresy i powiadomienia, np. gdy dekoder robi się za ciepły.

Od wersji 2.0 wtyczka ma **ekran ustawień (GUI)** na liście wtyczek: ustawienia brokera MQTT wpisujesz pilotem, a przełącznikami kategorii i poszczególnych czujników wybierasz, co trafia do Home Assistant. Są też dodatkowe czujniki (domyślnie wyłączone), m.in. aktualny kanał i program, głośność, ruch sieciowy i sygnał WiFi. Ping do routera jest domyślnie włączony i jest prawdziwym pingiem ICMP, więc działa też na routerach, które nie odpowiadają na połączenia TCP. Dziennik zmian: [decodermonitoring-changelog.md](decodermonitoring-changelog.md). 

Od wersji 2.3 jest też analiza multipleksów DVB-T2: osobne encje SNR i BER dla każdego MUX-a oraz przegląd MUX w czuwaniu co godzinę przez całą dobę (pomijany podczas nagrywania i zdalnego oglądania). W GUI każda kategoria i czujnik ma oznaczony tor danych [HACS] (integracja Enigma2 Monitor & Control) albo [MQTT].

Od wersji 3.0 ping do routera jest prawdziwym pingiem ICMP i jest domyślnie włączony, dekoder sam ogłasza się w sieci do autowykrywania przez integrację Enigma2 Monitor & Control, a pojedynczy błąd odczytu (obciążenie procesora, adres IP, prędkość łącza LAN, ping) nie przerywa już całego cyklu pomiarów. Naprawiono też ogłaszanie usługi autowykrywania (Avahi), które wcześniej mogło uniemożliwić start programu.

## Na czym bazuje

Nie bazuje na żadnej innej wtyczce — została napisana od zera, bo gotowe rozwiązania nie pokazywały w Home Assistant obciążenia procesora ani temperatury dekodera. Inspiracją był system monitor z Home Assistant, który pokazuje takie dane dla innych urządzeń. Program jest prosty i nie potrzebuje dodatkowych bibliotek: sam odczytuje stan dekodera i wysyła go przez MQTT.

## Jak wgrać i skonfigurować

### Krok 1: wgraj pakiet

Najprościej z feeda opkg — instrukcja: [feed/README.md](../feed/README.md). Po dodaniu feeda wtyczka pojawia się w menu instalacji wtyczek OpenATV, a aktualizacje przychodzą z aktualizacją systemu.

Albo ręcznie przez komputer:

1. Pobierz na komputer plik `decodermonitoring-plugin_3.0_all.ipk` z katalogu [`packages/`](../packages/).
2. W przeglądarce na komputerze otwórz stronę dekodera, np. `http://<adres-IP-dekodera>` (wpisz adres IP swojego dekodera), i zaloguj się.
3. Wejdź w zakładkę **Packages**. Jeśli nie ma opcji wgrywania plików, włącz ją w ustawieniach wtyczki OpenWebif na dekoderze (opcja wgrywania pakietów .ipk), zapisz i odśwież stronę.
4. Wybierz pobrany plik i zainstaluj. Instalator sam utworzy plik ustawień `/etc/decodermonitoring.conf` i ustawi jego prawa na `600`, żeby hasło widział tylko administrator dekodera. Przy aktualizacji instalator nie nadpisze istniejącego pliku z hasłem.

### Krok 2: wpisz ustawienia MQTT

Na dekoderze otwórz listę wtyczek i wybierz **DecoderMonitoring**. Wpisz adres brokera MQTT (często ten sam komputer co Home Assistant), port (zwykle `1883`), osobny login i hasło tylko dla dekodera, a potem zapisz zielonym przyciskiem. OK otwiera edycję pola tekstowego. Przełącznikami poniżej wybierasz, które kategorie i czujniki mają trafiać do Home Assistant.

Możesz też edytować plik ustawień przez komputer: w Eksploratorze Windows otwórz `\\<adres-IP-dekodera>` (adres swojego dekodera), wejdź w udział **Root**, potem w folder `etc` i otwórz `decodermonitoring.conf` w Notatniku, albo w terminalu dekodera (SSH albo terminal OpenWebif) wpisz:

```sh
nano /etc/decodermonitoring.conf
```

Zapis: Ctrl+O, Enter, wyjście: Ctrl+X. Program odczytuje plik w każdym cyklu, więc zmiany z GUI i z pliku działają bez restartu usługi. Hasło zostaje tylko na dekoderze — nie wysyłaj go nikomu i nie wpisuj do plików w internecie.

### Krok 3: sprawdź, czy działa

1. Zrestartuj dekoder albo samo GUI.
2. W Home Assistant (po discovery MQTT) pojawi się urządzenie o nazwie odczytanej z dekodera (producent i model, np. „Octagon SF8008 4K Supreme”) z odczytami: obciążenie, temperatura, pamięć, dysk i czas działania. Dane odświeżają się co minutę.
3. Jeśli chcesz sprawdzić dokładniej, połącz się z dekoderem przez SSH z komputera i wpisz `decodermonitoring --dry-run` (pokazuje odczyty bez wysyłania), a potem `decodermonitoring --once` (wysyła jeden komplet danych).

### Instalacja ręczna przez komputer (bez pakietu)

Pliki są w katalogu [`source/decodermonitoring/`](../source/decodermonitoring/). Skopiuj przez Sambę plik `decodermonitoring.py` na dekoder jako `/usr/bin/decodermonitoring`, plik `plugin.py` jako `/usr/lib/enigma2/python/Plugins/Extensions/DecoderMonitoring/plugin.py` (razem z pustym `__init__.py` i ikoną `plugin.png` z tego samego katalogu), plik `decodermonitoring.conf.example` jako `/etc/decodermonitoring.conf` (i wpisz w nim swoje ustawienia MQTT, jak w kroku 2), a plik `decodermonitoring.init` jako skrypt startowy usługi. Potem zrestartuj dekoder i sprawdź urządzenie w Home Assistant, jak w kroku 3.

### Instalacja jedną komendą z feeda (SSH)

Jeśli wolisz terminal, zaloguj się na dekoder przez SSH z komputera i wklej jedną linijkę — dodaje feed, odświeża listę pakietów i instaluje DecoderMonitoring:

```sh
echo "src/gz akszyn https://akszyn.github.io/Enigma2/feed" > /etc/opkg/akszyn-feed.conf && opkg update && opkg install decodermonitoring
```

Po instalacji zrestartuj dekoder z menu pilota („Uruchom ponownie”), a potem wpisz ustawienia MQTT w GUI wtyczki albo w pliku `/etc/decodermonitoring.conf` (krok 2 powyżej) — bez tego dekoder nie połączy się z brokerem. Aktualizacje będą przychodzić razem z aktualizacją systemu, a istniejący plik ustawień z hasłem nie zostanie nadpisany.

## Home Assistant przez integrację Enigma2 Monitor & Control

Podzespoły dekodera (CPU, temperatura, RAM, dyski, sieć, aktualizacje,
ping do routera) pobiera do Home Assistant integracja **Enigma2 Monitor
& Control**, bez brokera MQTT: dekoder udostępnia je pod adresem
`http://<adres-IP-dekodera>:8088/status.json` i sam ogłasza się w sieci
(autowykrywanie zeroconf), więc przy dodawaniu integracji Home Assistant
powinien sam go znaleźć. Sygnał anteny/MUX i czujniki TV zostają na
MQTT, bo to zdarzenia wysyłane od razu, z historią do wykresów. Szybkie
dodanie: HACS (Katalog społeczności) → Custom repositories →
`https://github.com/Akszyn/Enigma2` (kategoria Integration) → pobierz
integrację → restart Home Assistant → dodaj integrację Enigma2 Monitor
& Control (dekoder wykryje się sam albo wpisz jego adres IP). Pełna
instrukcja: [docs/hacs.md](../docs/hacs.md).

## Jak usunąć

Jedną komendą przez SSH z komputera:

```sh
opkg remove decodermonitoring
```

Możesz też odinstalować pakiet w menedżerze oprogramowania dekodera. Po usunięciu zrestartuj dekoder z menu pilota. Plik ustawień `/etc/decodermonitoring.conf` zostaje na dekoderze (żeby ponowna instalacja nie kasowała hasła) — jeśli chcesz go usunąć, skasuj go przez Sambę albo komendą `rm /etc/decodermonitoring.conf`. Urządzenie zniknie z Home Assistant po usunięciu go w integracji Enigma2 Monitor & Control i w integracji MQTT.

## Uwagi

- Hasło wpisuj tylko w GUI wtyczki albo w pliku na dekoderze. Nie wysyłaj go nikomu i nie wpisuj do plików w internecie.
- Konto MQTT najlepiej ograniczyć do publikacji tematów dekodera — bez uprawnień administratora Home Assistant.
- W Home Assistant główne odczyty (CPU, temperatura, RAM, dysk, pendrive, SNR dB i lock) są w sekcji Sensory, a pozostałe w sekcji Diagnostyka.
- Gdy dekoder jest wyłączony, po pięciu minutach odczyty w Home Assistant pokażą się jako niedostępne, zamiast udawać, że wszystko działa.
- Dodatek odczytuje stan dekodera i niczego w nim nie zmienia — poza przeglądem MUX w czuwaniu, który na chwilę przełącza kanał, żeby zmierzyć sygnał każdego multipleksu, i wraca na poprzedni kanał.
- **Aktualizacja Enigmy** i **Pakiety do aktualizacji** — czy w feedzie OpenATV są nowsze pakiety niż zainstalowane; sprawdzenie co 6 godzin, więc w Home Assistant da się zrobić powiadomienie o dostępnej aktualizacji.
- Przy pierwszym uruchomieniu po aktualizacji wtyczka pokazuje raz ekran „co nowego”.

## Dane techniczne

- Pakiet `decodermonitoring-plugin_3.0_all.ipk` waży około 26 KB, bez zależności poza Pythonem 3 z obrazu.
- Łączy się z brokerem MQTT raz na minutę (interwał ustawialny w GUI), wysyła odczyty i się rozłącza; nie utrzymuje stałego połączenia i nie przyjmuje poleceń.
- Wysyła między innymi temperaturę, obciążenie i częstotliwość CPU, load 1/5/15 minut, pamięć RAM i swap, dysk i pendrive `/media/usb`, jakość sygnału tunera z lockiem, wersję OpenATV, numer slotu i czas pracy dekodera. W czuwaniu odczyty tunera są puste, a lock pokazuje brak blokady.
- Przygotowana dla Octagona SF8008 z OpenATV 8.0.1.

## Słowa kluczowe / Keywords

monitorowanie dekodera, temperatura procesora dekodera, obciążenie CPU, pamięć RAM, zajętość dysku, Home Assistant, MQTT, Mosquitto, Grafana, InfluxDB, czujniki dekodera, ustawienia MQTT pilotem, ekran ustawień wtyczki, ping do routera, autowykrywanie zeroconf, Enigma2 Monitor & Control, status.json, Enigma2 plugin, OpenATV plugin, Octagon SF8008, receiver monitoring, CPU temperature, CPU load, memory usage, disk usage, system monitor, sensors, settings screen.

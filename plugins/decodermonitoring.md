# DecoderMonitoring — monitorowanie dekodera w Home Assistant przez MQTT (temperatura CPU, obciążenie)

## Co to robi

Jeśli masz w domu Home Assistant, ten dodatek pokazuje w nim, jak pracuje dekoder:

- jak mocno jest obciążony i z jaką częstotliwością pracuje procesor,
- jak ciepły jest w środku,
- ile pamięci RAM i swap oraz miejsca na dysku i pendrivie mu zostało,
- jaka jest jakość sygnału tunera (SNR, AGC, BER) i czy tuner ma lock,
- jaka wersja OpenATV działa i z którego slotu,
- jak długo działa bez wyłączania.

Dane idą przez **MQTT** (np. Mosquitto w Home Assistant), odświeżają się co minutę, więc można z nich robić wykresy i powiadomienia, np. gdy dekoder robi się za ciepły.

## Na czym bazuje

Nie bazuje na żadnej innej wtyczce — została napisana od zera, bo gotowe rozwiązania nie pokazywały w Home Assistant obciążenia procesora ani temperatury dekodera. Inspiracją był system monitor z Home Assistant, który pokazuje takie dane dla innych urządzeń. Program jest prosty i nie potrzebuje dodatkowych bibliotek: sam odczytuje stan dekodera i wysyła go przez MQTT.

## Jak wgrać i skonfigurować przez komputer

### Krok 1: wgraj pakiet

1. Pobierz na komputer plik `decodermonitoring-plugin_1.2_all.ipk` z katalogu [`packages/`](../packages/).
2. W przeglądarce na komputerze otwórz stronę dekodera, np. `http://192.168.1.50` (wpisz adres IP swojego dekodera), i zaloguj się.
3. Wejdź w zakładkę **Packages**. Jeśli nie ma opcji wgrywania plików, włącz ją w ustawieniach wtyczki OpenWebif na dekoderze (opcja wgrywania pakietów .ipk), zapisz i odśwież stronę.
4. Wybierz pobrany plik i zainstaluj. Instalator sam utworzy plik ustawień `/etc/decodermonitoring.conf` i ustawi jego prawa na `600`, żeby hasło widział tylko administrator dekodera. Przy aktualizacji instalator nie nadpisze istniejącego pliku z hasłem.

### Krok 2: wpisz ustawienia MQTT

1. W Eksploratorze Windows otwórz `\\192.168.1.50` (adres swojego dekodera), wejdź w udział **Root**, potem w folder `etc`.
2. Otwórz plik `decodermonitoring.conf` w Notatniku i podmień tylko wartości: adres **brokera MQTT** (często ten sam komputer co Home Assistant), port (zwykle `1883`) oraz osobny login i hasło tylko dla dekodera.

   Możesz też edytować plik w terminalu dekodera (SSH albo terminal OpenWebif):

   ```sh
   nano /etc/decodermonitoring.conf
   ```

   Zapis: Ctrl+O, Enter, wyjście: Ctrl+X.
3. Zapisz plik. Hasło zostaje tylko na dekoderze — nie wysyłaj go nikomu i nie wpisuj do plików w internecie.

### Krok 3: sprawdź, czy działa

1. Zrestartuj dekoder albo samo GUI.
2. W Home Assistant (po discovery MQTT) pojawi się urządzenie o nazwie odczytanej z dekodera (producent i model, np. „Octagon SF8008 4K Supreme”) z odczytami: obciążenie, temperatura, pamięć, dysk i czas działania. Dane odświeżają się co minutę.
3. Jeśli chcesz sprawdzić dokładniej, połącz się z dekoderem przez SSH z komputera i wpisz `decodermonitoring --dry-run` (pokazuje odczyty bez wysyłania), a potem `decodermonitoring --once` (wysyła jeden komplet danych).

### Instalacja ręczna przez komputer (bez pakietu)

Pliki są w katalogu [`source/decodermonitoring/`](../source/decodermonitoring/). Skopiuj przez Sambę plik `decodermonitoring.py` na dekoder jako `/usr/bin/decodermonitoring`, plik `decodermonitoring.conf.example` jako `/etc/decodermonitoring.conf` (i wpisz w nim swoje ustawienia MQTT, jak w kroku 2), a plik `decodermonitoring.init` jako skrypt startowy usługi. Potem zrestartuj dekoder i sprawdź urządzenie w Home Assistant, jak w kroku 3.

### Instalacja jedną komendą (SSH)

Jeśli wolisz terminal, zaloguj się na dekoder przez SSH z komputera i wklej jedną linijkę:

```sh
wget -O /tmp/decodermonitoring-plugin_1.2_all.ipk https://raw.githubusercontent.com/Akszyn/Enigma2/main/packages/decodermonitoring-plugin_1.2_all.ipk && opkg install /tmp/decodermonitoring-plugin_1.2_all.ipk && reboot
```

Jeśli pobieranie przez `wget` wysypie się błędem HTTPS, użyj tej samej linijki z `curl -L -o` zamiast `wget -O`. Po instalacji i tak trzeba wpisać ustawienia MQTT w pliku `/etc/decodermonitoring.conf` (krok 2 powyżej) — bez tego dekoder nie połączy się z brokerem.

## Jak usunąć

Odinstaluj pakiet w menedżerze oprogramowania dekodera albo usuń pliki `/usr/bin/decodermonitoring` i `/etc/decodermonitoring.conf` przez Sambę, a potem zrestartuj dekoder. Urządzenie „Dekoder Octagon” zniknie z Home Assistant po usunięciu go w integracji MQTT.

## Uwagi

- Hasło wpisuj tylko w pliku na dekoderze. Nie wysyłaj go nikomu i nie wpisuj do plików w internecie.
- Konto MQTT najlepiej ograniczyć do publikacji tematów dekodera — bez uprawnień administratora Home Assistant.
- W Home Assistant główne odczyty (CPU, temperatura, RAM, dysk, pendrive, SNR dB i lock) są w sekcji Sensory, a pozostałe w sekcji Diagnostyka.
- Gdy dekoder jest wyłączony, po trzech minutach odczyty w Home Assistant pokażą się jako niedostępne, zamiast udawać, że wszystko działa.
- Dodatek tylko odczytuje stan dekodera. Niczego w nim nie zmienia.

- **Aktualizacja Enigmy** i **Pakiety do aktualizacji** — czy w feedzie OpenATV są nowsze pakiety niż zainstalowane; sprawdzenie co 6 godzin, więc w Home Assistant da się zrobić powiadomienie o dostępnej aktualizacji.

## Dane techniczne

- Pakiet `decodermonitoring-plugin_1.2_all.ipk` waży około 6,9 KB, bez zależności poza Pythonem 3 z obrazu.
- Łączy się z brokerem MQTT raz na minutę, wysyła odczyty i się rozłącza; nie utrzymuje stałego połączenia i nie przyjmuje poleceń.
- Wysyła między innymi temperaturę, obciążenie i częstotliwość CPU, load 1/5/15 minut, pamięć RAM i swap, dysk i pendrive `/media/usb`, jakość sygnału tunera z lockiem, wersję OpenATV, numer slotu i czas pracy dekodera. W czuwaniu odczyty tunera są puste, a lock pokazuje brak blokady.
- Przygotowana dla Octagona SF8008 z OpenATV 8.0.1.

## Słowa kluczowe / Keywords

monitorowanie dekodera, temperatura procesora dekodera, obciążenie CPU, pamięć RAM, zajętość dysku, Home Assistant, MQTT, Mosquitto, Grafana, InfluxDB, czujniki dekodera, Enigma2 plugin, OpenATV plugin, Octagon SF8008, receiver monitoring, CPU temperature, CPU load, memory usage, disk usage, system monitor, sensors.

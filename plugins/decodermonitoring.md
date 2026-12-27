# DecoderMonitoring — stan dekodera w Home Assistant

## Co to robi

Jeśli masz w domu Home Assistant, ten dodatek pokazuje w nim, jak pracuje dekoder:

- jak mocno jest obciążony,
- jak ciepły jest w środku,
- ile pamięci i miejsca na dysku mu zostało,
- jak długo działa bez wyłączania.

Dane idą przez **MQTT** (np. Mosquitto w Home Assistant), odświeżają się co minutę, więc można z nich robić wykresy i powiadomienia, np. gdy dekoder robi się za ciepły.

## Na czym bazuje

Nie bazuje na żadnej innej wtyczce — została napisana od zera, bo gotowe rozwiązania nie pokazywały w Home Assistant obciążenia procesora ani temperatury dekodera. Inspiracją był system monitor z Home Assistant, który pokazuje takie dane dla innych urządzeń. Program jest prosty i nie potrzebuje dodatkowych bibliotek: sam odczytuje stan dekodera i wysyła go przez MQTT.

## Jak włączyć

Najprościej: pobierz gotowy pakiet z katalogu [`packages/`](../packages/) i wgraj go na dekoder przez stronę dekodera (OpenWebif, zakładka Packages), a potem wykonaj krok 2. Pliki do ręcznej instalacji są w katalogu [`source/decodermonitoring/`](../source/decodermonitoring/).

1. Skopiuj plik `decodermonitoring.py` na dekoder jako `/usr/bin/decodermonitoring` i pozwól go uruchamiać.
2. Instalator sam utworzy plik `/etc/decodermonitoring.conf` i ustawi jego prawa na `600`. Otwórz ten plik i podmień tylko adres **brokera MQTT** (często ten sam host co Home Assistant), port oraz osobny login i hasło tylko dla dekodera. Przy aktualizacji instalator nie nadpisze istniejącego pliku z hasłem.
3. Sprawdź, czy działa: wpisz na dekoderze `decodermonitoring --dry-run`, a potem `decodermonitoring --once`.
4. W Home Assistant (po discovery MQTT) pojawi się urządzenie „Dekoder Octagon" z odczytami.

## Uwagi

- Hasło wpisuj tylko w pliku na dekoderze. Nie wysyłaj go nikomu i nie wpisuj do plików w internecie.
- Konto MQTT najlepiej ograniczyć do publikacji tematów dekodera — bez uprawnień administratora Home Assistant.
- Gdy dekoder jest wyłączony, po trzech minutach odczyty w Home Assistant pokażą się jako niedostępne, zamiast udawać, że wszystko działa.
- Dodatek tylko odczytuje stan dekodera. Niczego w nim nie zmienia.

## Słowa kluczowe / Keywords

monitorowanie dekodera, temperatura procesora dekodera, obciążenie CPU, pamięć RAM, zajętość dysku, Home Assistant, MQTT, Mosquitto, Grafana, InfluxDB, czujniki dekodera, Enigma2 plugin, OpenATV plugin, Octagon SF8008, receiver monitoring, CPU temperature, CPU load, memory usage, disk usage, system monitor, sensors.

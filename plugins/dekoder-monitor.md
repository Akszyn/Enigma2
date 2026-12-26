# dekoder-monitor — stan dekodera w Home Assistant

## Co to robi

Jeśli masz w domu Home Assistant, ten dodatek pokazuje w nim, jak pracuje dekoder:

- jak mocno jest obciążony,
- jak ciepły jest w środku,
- ile pamięci i miejsca na dysku mu zostało,
- jak długo działa bez wyłączania.

Dane idą przez **MQTT** (np. Mosquitto w Home Assistant), odświeżają się co minutę, więc można z nich robić wykresy i powiadomienia, np. gdy dekoder robi się za ciepły.

## Jak włączyć

Najprościej: pobierz gotowy pakiet z katalogu [`packages/`](../packages/) i wgraj go na dekoder przez stronę dekodera (OpenWebif, zakładka Packages), a potem wykonaj krok 2. Pliki do ręcznej instalacji są w katalogu [`source/dekoder-monitor/`](../source/dekoder-monitor/).

1. Skopiuj plik `dekoder_monitor.py` na dekoder jako `/usr/bin/dekoder-monitor` i pozwól go uruchamiać.
2. Utwórz na dekoderze plik `/etc/dekoder-monitor.conf` na wzór [`dekoder-monitor.conf.example`](../source/dekoder-monitor/dekoder-monitor.conf.example). Wpisz adres **brokera MQTT** (często ten sam host co Home Assistant), port oraz osobny login i hasło tylko dla dekodera. Ustaw prawa pliku na `600`.
3. Sprawdź, czy działa: wpisz na dekoderze `dekoder-monitor --dry-run`, a potem `dekoder-monitor --once`.
4. W Home Assistant (po discovery MQTT) pojawi się urządzenie „Dekoder Octagon" z odczytami.

## Uwagi

- Hasło wpisuj tylko w pliku na dekoderze. Nie wysyłaj go nikomu i nie wpisuj do plików w internecie.
- Konto MQTT najlepiej ograniczyć do publikacji tematów dekodera — bez uprawnień administratora Home Assistant.
- Gdy dekoder jest wyłączony, po trzech minutach odczyty w Home Assistant pokażą się jako niedostępne, zamiast udawać, że wszystko działa.
- Dodatek tylko odczytuje stan dekodera. Niczego w nim nie zmienia.

# dekoder-monitor

Własny pakiet monitorujący stan dekodera Enigma2 i wysyłający go do Home Assistant przez MQTT — do wykresów w Grafanie i alertów.

## Co robi

Co 60 sekund publikuje przez MQTT:

- obciążenie CPU i load average,
- temperaturę CPU,
- zużycie RAM i dostępną pamięć,
- zajętość dysku systemowego i wolne miejsce na nagraniach,
- uptime.

Encje w Home Assistant tworzą się same przez MQTT discovery (urządzenie „Dekoder Octagon"). Brak danych przez 3 minuty oznacza encje jako niedostępne, zamiast pokazywać stare wartości.

## Instalacja

Źródło: [`zrodla/dekoder-monitor/dekoder_monitor.py`](../zrodla/dekoder-monitor/dekoder_monitor.py)

1. Wgraj `dekoder_monitor.py` na dekoder, np. jako `/usr/bin/dekoder-monitor`, i nadaj prawa wykonywania.
2. Utwórz `/etc/dekoder-monitor.conf` z adresem brokera MQTT oraz osobnym loginem i hasłem dla dekodera; ustaw prawa pliku na 600.
3. Sprawdź odczyt poleceniem `dekoder-monitor --dry-run`, potem `dekoder-monitor --once`.
4. W Home Assistant sprawdź urządzenie „Dekoder Octagon"; jeśli używasz InfluxDB, dodaj encje do eksportu, żeby widziała je Grafana.

## Uwagi

- Używaj wersji 1.1 — wersja 1.0 po wyłączeniu dekodera pokazywała ostatnie CPU/temperaturę bez końca.
- Hasło brokera MQTT trzymaj tylko w pliku konfiguracyjnym na dekoderze.
- Skrypt tylko czyta `/proc` i `/sys`; nie zmienia ustawień dekodera. Bez dodatkowych zależności.

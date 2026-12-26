# dekoder-monitor (własna)

- **Status u Adriana:** przygotowana 1.1, nieinstalowana
- **Dekoder:** Octagon SF8008 V3 Supreme Combo, OpenATV (Slot 2 stabilny = główny, Slot 1 beta = testy)

## Do czego służy

Monitor stanu do HA/Grafany: CPU, temperatura, RAM, load, dysk, wolne /media/hdd, uptime co 60 s przez MQTT do brokera na wyse; encje przez MQTT discovery, dalej HA -> InfluxDB -> Grafana.

## Instalacja

Pakiet dekoder-monitor_1.1_all.ipk z telefonu przez OpenWebif; konfiguracja /etc/dekoder-monitor.conf (prawa 600), osobny login MQTT.

## Uwagi

Używać 1.1, nie 1.0 (1.0 pokazywała stare CPU/temperaturę bez końca po wyłączeniu). Test najpierw beta Slot 1. Hasło brokera tylko w pliku na dekoderze.

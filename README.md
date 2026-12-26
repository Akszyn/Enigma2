# Enigma2 — Octagon SF8008 Adriana

Katalog wtyczek do dekodera z opisami znajduje się w katalogu `wtyczki/`.

Zbiór wtyczek do dekodera Adriana z opisem, statusem i uwagami. Stan na 2026-12-26. Stabilny Slot 2 jest systemem głównym, beta Slot 1 służy do testów — nowe wtyczki testować najpierw na becie.

| Wtyczka | Status |
|---|---|
| [OpenWebif](wtyczki/openwebif.md) | używana |
| [EPGImport + epg.ovh EPG+](wtyczki/epgimport.md) | zainstalowana na stabilnym Slot 2, źródło czeka na wgranie |
| [Tailscale](wtyczki/tailscale.md) | działa na stabilnym Slot 2 |
| [NighttimeDisplay (własna)](wtyczki/nighttime-display.md) | przygotowana, test na beta Slot 1, instalacja niepotwierdzona |
| [dekoder-monitor (własna)](wtyczki/dekoder-monitor.md) | przygotowana 1.1, nieinstalowana |
| [Pulse Dashboard](wtyczki/pulse-dashboard.md) | kandydat, nieinstalowana |
| [Simple Swap Manager](wtyczki/simple-swap-manager.md) | kandydat, nieinstalowana |
| [Enigma2 Connect (HA)](wtyczki/enigma2-connect.md) | kandydat częściowy |
| [hass-enigma2-mqtt + enigma2-mqtt-bridge](wtyczki/hass-enigma2-mqtt.md) | kandydat |
| [MyMetrixLite / motyw MetrixHD](wtyczki/mymetrixlite.md) | motyw, przeniesienie ustawień otwarte |
| [AIO Panel](wtyczki/aio-panel.md) | usunięta 2026-12-23, nie przywracać bez decyzji |
| [LCD4linux](wtyczki/lcd4linux.md) | rozważana i odrzucona |

## Zasady ogólne

- Nie przywracać całego backupu ustawień jednego slotu do drugiego.
- Flash Online kasuje Tailscale i własne pakiety — po nim instalować od nowa; zwykła aktualizacja pakietów to co innego.
- Stream Relay nie włączać dla wolnych kanałów naziemnych: wpis w /etc/enigma2/whitelist_streamrelay spowodował czarny ekran TV4.
- Sekrety (hasła MQTT/OpenWebif) tylko w plikach konfiguracyjnych na dekoderze, nigdy w tym repo.

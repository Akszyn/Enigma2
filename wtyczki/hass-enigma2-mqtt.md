# hass-enigma2-mqtt + enigma2-mqtt-bridge

- **Status u Adriana:** kandydat
- **Dekoder:** Octagon SF8008 V3 Supreme Combo, OpenATV (Slot 2 stabilny = główny, Slot 1 beta = testy)

## Do czego służy

Sterowanie dekoderem z HA przez MQTT bez pollingu OpenWebif: media_player, pilot, kanał/program, standby, nagrywanie, timery, zrzuty ekranu.

## Instalacja

Integracja HACS + wtyczka bridge na dekoderze (feed opkg autora albo instalator SSH z HA).

## Uwagi

Z metryk co najwyżej pamięć procesu Enigma2, nie CPU/temperatura systemu. OpenATV 7.x wspierane, 8.x do weryfikacji na beta.

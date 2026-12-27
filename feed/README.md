# Feed pakietów Enigma2 / Enigma2 package feed

Ten katalog to feed opkg z pakietami z tego repozytorium. Po dodaniu go na dekoderze wtyczki pojawiają się w menu instalacji wtyczek OpenATV, a aktualizacje przychodzą z aktualizacją systemu.

This directory is an opkg feed with the packages from this repository. After adding it on the receiver, the plugins appear in the OpenATV plugin installation menu and updates arrive with system updates.

## Jak dodać feed (przez komputer)

1. Połącz się z dekoderem przez SSH albo otwórz terminal w OpenWebif.
2. Wpisz jedną komendę:

```sh
echo "src/gz akszyn https://akszyn.github.io/Enigma2/feed" > /etc/opkg/akszyn-feed.conf && opkg update
```

3. Wejdź w menu instalacji wtyczek — na liście będą NightDarkStandby, DecoderMonitoring i PolishDVBT2EPGPlus.

## How to add the feed (from a computer)

1. Connect to the receiver over SSH or open the terminal in OpenWebif.
2. Run one command:

```sh
echo "src/gz akszyn https://akszyn.github.io/Enigma2/feed" > /etc/opkg/akszyn-feed.conf && opkg update
```

3. Open the plugin installation menu — NightDarkStandby, DecoderMonitoring and PolishDVBT2EPGPlus will be listed.

## Pakiety / Packages

- `enigma2-plugin-extensions-nightdarkstandby` — wyświetlacz i dioda LED wyłączone nocą w czuwaniu (zachód–wschód słońca) / front display and standby LED off at night (sunset to sunrise).
- `decodermonitoring` — temperatura i obciążenie CPU, RAM i dysk dekodera w Home Assistant przez MQTT / receiver CPU temperature and load, RAM and disk in Home Assistant via MQTT.
- `polishdvbt2epgplus` — lista 41 polskich kanałów DVB-T2 dla EPG+ z piconami / Polish DVB-T2 channel list for EPG+ with picons.

## Uwaga o restarcie / Restart note

Po instalacji pakietów restartuj dekoder z menu pilota („Uruchom ponownie”), a nie komendą `reboot` z terminala — twardy restart może nie zapisać danych EPG i program zniknie do następnego importu. / After installing packages, restart the receiver from the remote menu, not with the `reboot` terminal command — a hard restart may not save EPG data and the guide will be empty until the next import.

## Jak usunąć feed / Removing the feed

```sh
rm /etc/opkg/akszyn-feed.conf && opkg update
```

Zainstalowane pakiety zostają; znika tylko źródło aktualizacji. / Installed packages stay; only the update source is removed.

## Słowa kluczowe / Keywords

Enigma2 feed, OpenATV feed, opkg feed, plugin feed, ipk repository, enigma2-plugin-extensions, NightDarkStandby, DecoderMonitoring, PolishDVBT2EPGPlus, Octagon SF8008, display dimming, standby LED, EPG, picons, Home Assistant, MQTT.

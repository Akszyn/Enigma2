# Gotowe pakiety do wgrania na dekoder

Pakiety `.ipk` instaluje się przez stronę dekodera w przeglądarce (OpenWebif, zakładka Packages) albo z pendrive'a w menu dekodera. Po wgraniu uruchom dekoder ponownie. Można je też zainstalować z feeda opkg — instrukcja: [feed/README.md](../feed/README.md).

| Plik | Co instaluje |
|---|---|
| `nightdarkstandby-plugin_2.1_all.ipk` | NightDarkStandby — nocą wyłącza wyświetlacz i diodę dekodera w czuwaniu, ma ekran ustawień na liście wtyczek. Opis: [`plugins/nightdarkstandby.md`](../plugins/nightdarkstandby.md). |
| `nightdarkstandby-test.ipk` | NightDarkStandby w wersji testowej — wymusza tryb nocny niezależnie od pory dnia, do sprawdzenia gaszenia wyświetlacza i diody w czuwaniu. Po teście zainstaluj wersję normalną. Opis: [`plugins/nightdarkstandby.md`](../plugins/nightdarkstandby.md). |
| `decodermonitoring-plugin_2.3_all.ipk` | DecoderMonitoring — podzespoły dekodera w Home Assistant przez integrację HACS, sygnał anteny/MUX i TV przez MQTT, z analizą multipleksów i przeglądem MUX w czuwaniu. Ustawienia wpisujesz w GUI wtyczki na liście wtyczek albo w pliku `/etc/decodermonitoring.conf` na dekoderze. Opis: [`plugins/decodermonitoring.md`](../plugins/decodermonitoring.md). |
| `polishdvbt2epgplus_1.0_all.ipk` | PolishDVBT2EPGPlus — lista 41 polskich kanałów DVB-T2 dla EPG+ z epg.ovh wraz z piconami w pamięci dekodera; sama zaznacza źródło w EPGImport, włącza automatyczny import codziennie o 3:30, czyszczenie starego EPG przed importem i pokazywanie EPGImport na liście wtyczek. Wymaga wtyczki EPGImport, która pobiera program z internetu. Opis: [`plugins/polishdvbt2epgplus.md`](../plugins/polishdvbt2epgplus.md). |

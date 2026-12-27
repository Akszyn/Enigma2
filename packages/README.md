# Gotowe pakiety do wgrania na dekoder

Pakiety `.ipk` instaluje się przez stronę dekodera w przeglądarce (OpenWebif, zakładka Packages) albo z pendrive'a w menu dekodera. Po wgraniu uruchom dekoder ponownie.

| Plik | Co instaluje |
|---|---|
| `nightdarkstandby_1.2_all.ipk` | NightDarkStandby — nocą wyłącza wyświetlacz i diodę dekodera w czuwaniu. Opis: [`plugins/nightdarkstandby.md`](../plugins/nightdarkstandby.md). |
| `nightdarkstandby-test.ipk` | NightDarkStandby w wersji testowej — wymusza tryb nocny niezależnie od pory dnia, do sprawdzenia gaszenia wyświetlacza i diody w czuwaniu. Po teście zainstaluj wersję 1.2. Opis: [`plugins/nightdarkstandby.md`](../plugins/nightdarkstandby.md). |
| `decodemonitoring_1.1_all.ipk` | DecoderMonitoring — pokazuje obciążenie, temperaturę, pamięć i dysk dekodera w Home Assistant. Po instalacji trzeba jeszcze wpisać ustawienia w pliku `/etc/decodemonitoring.conf` na dekoderze. Opis: [`plugins/decodemonitoring.md`](../plugins/decodemonitoring.md). |
| `polishdvbt2epgplus_1.1_all.ipk` | PolishDVBT2EPGPlus — lista 41 polskich kanałów DVB-T2 dla EPG+ z epg.ovh wraz z piconami w pamięci dekodera; sama zaznacza źródło w EPGImport, włącza automatyczny import codziennie o 6:00 i czyszczenie starego EPG przed importem. Wymaga wtyczki EPGImport, która pobiera program z internetu. Opis: [`plugins/polishdvbt2epgplus.md`](../plugins/polishdvbt2epgplus.md). |

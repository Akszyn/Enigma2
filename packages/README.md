# Gotowe pakiety do wgrania na dekoder

Pakiety `.ipk` instaluje się przez stronę dekodera w przeglądarce (OpenWebif, zakładka Packages) albo z pendrive'a w menu dekodera. Po wgraniu uruchom dekoder ponownie.

| Plik | Co instaluje |
|---|---|
| `nightdarkstandby_1.2_all.ipk` | NightDarkStandby — nocą wyłącza wyświetlacz i diodę dekodera w czuwaniu. Opis: [`plugins/nightdarkstandby.md`](../plugins/nightdarkstandby.md). |
| `nightdarkstandby-test.ipk` | NightDarkStandby w wersji testowej — wymusza tryb nocny niezależnie od pory dnia, do sprawdzenia gaszenia wyświetlacza i diody w czuwaniu. Po teście zainstaluj wersję 1.2. Opis: [`plugins/nightdarkstandby.md`](../plugins/nightdarkstandby.md). |
| `decodermonitoring_1.2_all.ipk` | DecoderMonitoring — pokazuje obciążenie, temperaturę, pamięć i dysk dekodera w Home Assistant. Instalator sam tworzy plik `/etc/decodermonitoring.conf`; po instalacji trzeba w nim tylko podmienić adres brokera oraz login i hasło MQTT na własne. Opis: [`plugins/decodermonitoring.md`](../plugins/decodermonitoring.md). |

# DecoderMonitoring 3.0 — pliki

Program pokazuje w Home Assistant obciążenie, temperaturę, pamięć i dysk dekodera. Pełny opis:
[`plugins/decodermonitoring.md`](../../plugins/decodermonitoring.md).

| Plik | Do czego służy |
|---|---|
| `decodermonitoring.py` | Sam program. Kopiuje się go na dekoder jako `/usr/bin/decodermonitoring` i pozwala uruchamiać. Co minutę (albo co ustawiony interwał) wysyła odczyty do Home Assistant. |
| `plugin.py` | Ekran ustawień (GUI) na liście wtyczek. Kopiuje się go na dekoder jako `/usr/lib/enigma2/python/Plugins/Extensions/DecoderMonitoring/plugin.py`, razem z pustym `__init__.py` i ikoną `plugin.png` z tego katalogu. |
| `decodermonitoring.init` | Skrypt startowy: kopiuje się go na dekoder jako `/etc/init.d/decodermonitoring`, żeby program wstawał sam po restarcie dekodera. |
| `decodermonitoring.conf.example` | Przykład ustawień: adres brokera MQTT oraz login i hasło dla dekodera. Na dekoderze ma się nazywać `/etc/decodermonitoring.conf`. |

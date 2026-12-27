# DecoderMonitoring — pliki

Program pokazuje w Home Assistant obciążenie, temperaturę, pamięć i dysk dekodera. Pełny opis: [`plugins/decodermonitoring.md`](../../plugins/decodermonitoring.md).

| Plik | Do czego służy |
|---|---|
| `decodermonitoring.py` | Sam program. Kopiuje się go na dekoder jako `/usr/bin/decodermonitoring` i pozwala uruchamiać. Co minutę wysyła odczyty do Home Assistant. |
| `decodermonitoring.init` | Skrypt startowy: kopiuje się go na dekoder jako `/etc/init.d/decodermonitoring`, żeby program wstawał sam po restarcie dekodera. |
| `decodermonitoring.conf.example` | Przykład ustawień: adres Home Assistant oraz login i hasło dla dekodera. Na dekoderze ma się nazywać `/etc/decodermonitoring.conf`. |

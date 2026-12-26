# DecoderMonitoring — pliki

Program pokazuje w Home Assistant obciążenie, temperaturę, pamięć i dysk dekodera. Pełny opis: [`plugins/decodemonitoring.md`](../../plugins/decodemonitoring.md).

| Plik | Do czego służy |
|---|---|
| `decodemonitoring.py` | Sam program. Kopiuje się go na dekoder jako `/usr/bin/decodemonitoring` i pozwala uruchamiać. Co minutę wysyła odczyty do Home Assistant. |
| `decodemonitoring.init` | Skrypt startowy: kopiuje się go na dekoder jako `/etc/init.d/decodemonitoring`, żeby program wstawał sam po restarcie dekodera. |
| `decodemonitoring.conf.example` | Przykład ustawień: adres Home Assistant oraz login i hasło dla dekodera. Na dekoderze ma się nazywać `/etc/decodemonitoring.conf`. |

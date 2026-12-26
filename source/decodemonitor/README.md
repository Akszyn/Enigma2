# DecoderMonitor — pliki

Program pokazuje w Home Assistant obciążenie, temperaturę, pamięć i dysk dekodera. Pełny opis: [`plugins/decodemonitor.md`](../../plugins/decodemonitor.md).

| Plik | Do czego służy |
|---|---|
| `decodemonitor.py` | Sam program. Kopiuje się go na dekoder jako `/usr/bin/decodemonitor` i pozwala uruchamiać. Co minutę wysyła odczyty do Home Assistant. |
| `decodemonitor.init` | Skrypt startowy: kopiuje się go na dekoder jako `/etc/init.d/decodemonitor`, żeby program wstawał sam po restarcie dekodera. |
| `decodemonitor.conf.example` | Przykład ustawień: adres Home Assistant oraz login i hasło dla dekodera. Na dekoderze ma się nazywać `/etc/decodemonitor.conf`. |

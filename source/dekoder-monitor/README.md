# dekoder-monitor — pliki

Program pokazuje w Home Assistant obciążenie, temperaturę, pamięć i dysk dekodera. Pełny opis: [`plugins/dekoder-monitor.md`](../../plugins/dekoder-monitor.md).

| Plik | Do czego służy |
|---|---|
| `dekoder_monitor.py` | Sam program. Kopiuje się go na dekoder jako `/usr/bin/dekoder-monitor` i pozwala uruchamiać. Co minutę wysyła odczyty do Home Assistant. |
| `dekoder-monitor.init` | Skrypt startowy: kopiuje się go na dekoder jako `/etc/init.d/dekoder-monitor`, żeby program wstawał sam po restarcie dekodera. |
| `dekoder-monitor.conf.example` | Przykład ustawień: adres Home Assistant oraz login i hasło dla dekodera. Na dekoderze ma się nazywać `/etc/dekoder-monitor.conf`. |

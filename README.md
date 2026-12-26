# Wtyczki Enigma2 / OpenATV — katalog z opisami

Zbiór opisów wtyczek i narzędzi do dekoderów Enigma2 (testowane na Octagon SF8008, OpenATV). Każdy plik w katalogu `wtyczki/` opisuje, co dana wtyczka robi, jak ją zainstalować i na co uważać — tak, aby inni mogli ją znaleźć i wgrać u siebie.

| Wtyczka | Co robi |
|---|---|
| [OpenWebif](wtyczki/openwebif.md) | Interfejs WWW dekodera: kanały, EPG, timery, nagrania, instalacja pakietów .ipk |
| [EPGImport + epg.ovh EPG+](wtyczki/epgimport.md) | Import programu telewizyjnego XMLTV (polskie EPG+) |
| [Tailscale](wtyczki/tailscale.md) | Zdalny dostęp do dekodera przez VPN tailnet |
| [NighttimeDisplay](wtyczki/nighttime-display.md) | Gasi wyświetlacz i diodę LED w standby nocą (zachód–wschód słońca) |
| [dekoder-monitor](wtyczki/dekoder-monitor.md) | Wysyła CPU, temperaturę, RAM i dysk dekodera do Home Assistant przez MQTT |
| [MyMetrixLite / MetrixHD](wtyczki/mymetrixlite.md) | Konfiguracja skina MetrixHD |
| [AIO Panel](wtyczki/aio-panel.md) | Panel z gotowymi listami kanałów satelitarnych |
| [LCD4linux](wtyczki/lcd4linux.md) | Rozbudowane ekrany LCD i nocna jasność |

Pakiety `.ipk` własnych wtyczek (NighttimeDisplay, dekoder-monitor) trafiają do katalogu `pakiety/`.

## Uwagi ogólne

- Nowe wtyczki warto testować najpierw na osobnym slocie MultiBoot.
- Flash Online kasuje dodatkowe pakiety i ich konfigurację — po nim instalacja od nowa; zwykła aktualizacja pakietów to co innego.
- Hasła i sekrety trzymaj tylko w plikach konfiguracyjnych na dekoderze, nigdy w repozytorium.

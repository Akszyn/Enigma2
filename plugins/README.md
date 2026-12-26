# Opisy wtyczek

Każdy plik poniżej opisuje jedną wtyczkę do dekodera: co robi, jak ją wgrać krok po kroku i na co uważać.

| Wtyczka | Co robi | Jak wgrać w skrócie |
|---|---|---|
| [PolishDVBT2EPGPlus](polishdvbt2epgplus.md) | Lista polskich kanałów DVB-T2 dla programu EPG+ (epg.ovh); to nie wtyczka, tylko pliki dla wtyczki EPGImport | Zainstaluj z listy dodatków dekodera, wgraj pliki źródła z [`source/polishdvbt2epgplus/`](../source/polishdvbt2epgplus/) do `/etc/epgimport/`, uruchom dekoder ponownie i pobierz program |
| [Tailscale](tailscale.md) | Dostęp do dekodera z telefonu poza domem | Zainstaluj pakiety `tailscale` i `tailscaled` z listy dodatków, potem połącz dekoder z kontem Tailscale trzema poleceniami przez SSH |
| [NightDarkStandby](nightdarkstandby.md) | Nocą wyłącza wyświetlacz i diodę w czuwaniu | Wgraj gotowy pakiet z [`packages/`](../packages/) przez stronę dekodera (OpenWebif → Packages) albo skopiuj `plugin.py` ze [`source/nightdarkstandby/`](../source/nightdarkstandby/) na dekoder; potem uruchom dekoder ponownie |
| [DecoderMonitoring](decodemonitoring.md) | Stan dekodera w Home Assistant | Wgraj gotowy pakiet z [`packages/`](../packages/) przez stronę dekodera, wpisz ustawienia w `/etc/decodemonitoring.conf` i sprawdź odczyty w Home Assistant |

## Sposoby wgrywania

- **Z listy dodatków dekodera** — w menu dekodera otwórz listę wtyczek/dodatków, wybierz dodatek i potwierdź instalację. Dekoder pobierze go sam z internetu.
- **Gotowy pakiet `.ipk`** — pobierz plik z katalogu [`packages/`](../packages/) na telefon lub komputer, otwórz w przeglądarce stronę dekodera (OpenWebif), wejdź w zakładkę Packages i wgraj plik. Jeśli zakładki nie widać, włącz w ustawieniach OpenWebif opcję „Allow IPK Upload".
- **Ręczne kopiowanie plików** — pliki z katalogu [`source/`](../source/) kopiuje się na dekoder z komputera przez sieć domową (Samba), tak jak na dysk sieciowy, we wskazane w opisie miejsce.

Po wgraniu wtyczki uruchom ponownie wygląd dekodera (restart GUI) albo cały dekoder, żeby wtyczka zaczęła działać.

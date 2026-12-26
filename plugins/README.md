# Opisy wtyczek

Każdy plik poniżej opisuje jedną wtyczkę do dekodera: co robi, jak ją wgrać krok po kroku i na co uważać.

| Wtyczka | Co robi | Jak wgrać w skrócie |
|---|---|---|
| [EPGImport](epgimport.md) | Pobiera program telewizyjny z internetu | Zainstaluj z listy dodatków dekodera, wgraj pliki źródła z [`source/epgimport-epg-ovh/`](../source/epgimport-epg-ovh/) do `/etc/epgimport/`, uruchom dekoder ponownie i pobierz program |
| [Tailscale](tailscale.md) | Dostęp do dekodera z telefonu poza domem | Zainstaluj pakiety `tailscale` i `tailscaled` z listy dodatków, potem połącz dekoder z kontem Tailscale trzema poleceniami przez SSH |
| [NighttimeDisplay](nighttime-display.md) | Nocą wyłącza wyświetlacz i diodę w czuwaniu | Wgraj gotowy pakiet z [`packages/`](../packages/) przez stronę dekodera (OpenWebif → Packages) albo skopiuj `plugin.py` ze [`source/nighttimedisplay/`](../source/nighttimedisplay/) na dekoder; potem uruchom dekoder ponownie |
| [dekoder-monitor](dekoder-monitor.md) | Stan dekodera w Home Assistant | Wgraj gotowy pakiet z [`packages/`](../packages/) przez stronę dekodera, wpisz ustawienia w `/etc/dekoder-monitor.conf` i sprawdź odczyty w Home Assistant |
| [MyMetrixLite](mymetrixlite.md) | Wygląd menu dekodera | Zwykle już jest w dekoderze z systemem OpenATV; znajdź go na liście wtyczek i ustaw wygląd w menu |

## Sposoby wgrywania

- **Z listy dodatków dekodera** — w menu dekodera otwórz listę wtyczek/dodatków, wybierz dodatek i potwierdź instalację. Dekoder pobierze go sam z internetu.
- **Gotowy pakiet `.ipk`** — pobierz plik z katalogu [`packages/`](../packages/) na telefon lub komputer, otwórz w przeglądarce stronę dekodera (OpenWebif), wejdź w zakładkę Packages i wgraj plik. Jeśli zakładki nie widać, włącz w ustawieniach OpenWebif opcję „Allow IPK Upload".
- **Ręczne kopiowanie plików** — pliki z katalogu [`source/`](../source/) kopiuje się na dekoder z komputera przez sieć domową (Samba), tak jak na dysk sieciowy, we wskazane w opisie miejsce.

Po wgraniu wtyczki uruchom ponownie wygląd dekodera (restart GUI) albo cały dekoder, żeby wtyczka zaczęła działać.

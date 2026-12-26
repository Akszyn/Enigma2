# EPGImport + epg.ovh EPG+

- **Status u Adriana:** zainstalowana na stabilnym Slot 2, źródło czeka na wgranie
- **Dekoder:** Octagon SF8008 V3 Supreme Combo, OpenATV (Slot 2 stabilny = główny, Slot 1 beta = testy)

## Do czego służy

Importuje XMLTV do cache EPG Enigma2. Adrian preferuje epg.ovh EPG+ (pltv) zamiast standardowego pl.xml.

## Instalacja

Feed OpenATV: pakiet epgimport. Własne źródło: epgovh.sources.xml + epgovh.channels.xml do /etc/epgimport/ przez Sambę, restart GUI, wybór źródła, import ręczny.

## Uwagi

Wtyczka może być ukryta na liście wtyczek (Show EPGImport in plugins OFF) — zainstalowane pakiety z feedu zostają oznaczone zielonym ptaszkiem. Pakiet źródeł obejmuje 51 kanałów; pominięto m.in. kanały testowe/kodowane i HbbTV bez odpowiedników EPG+.

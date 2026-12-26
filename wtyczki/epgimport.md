# EPGImport + epg.ovh EPG+

Importuje program telewizyjny w formacie XMLTV do pamięci EPG dekodera Enigma2. Przydatne, gdy EPG z sygnału DVB jest ubogie albo go brakuje.

## Co robi

- Pobiera XMLTV z wybranych źródeł (m.in. Rytec) według harmonogramu.
- Dla polskich kanałów można użyć źródła EPG+ z serwisu epg.ovh (plik pltv), bogatszego niż standardowy pl.xml.

## Instalacja

1. Feed OpenATV: pakiet `epgimport` (enigma2-plugin-extensions-epgimport).
2. Własne źródło epg.ovh EPG+: wgraj [`epgovh.sources.xml`](../zrodla/epgimport-epg-ovh/epgovh.sources.xml) i [`epgovh.channels.xml`](../zrodla/epgimport-epg-ovh/epgovh.channels.xml) do `/etc/epgimport/` (np. przez Sambę), zrestartuj GUI, wybierz źródło w EPGImport i uruchom import.

## Uwagi

- Wtyczka może być ukryta na liście wtyczek (opcja „Show EPGImport in plugins" wyłączona) — to nie znaczy, że nie jest zainstalowana.
- Mapowanie kanałów (channels.xml) musi pasować do referencji usług w Twojej liście kanałów, inaczej EPG nie przypisze się do kanałów.

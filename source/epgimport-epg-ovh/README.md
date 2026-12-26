# Źródło programu telewizyjnego epg.ovh EPG+ — pliki

Pliki dla dodatku EPGImport, który pobiera polski program telewizyjny z internetu. Pełny opis: [`plugins/epgimport.md`](../../plugins/epgimport.md).

| Plik | Do czego służy |
|---|---|
| `epgovh.sources.xml` | Mówi dodatkowi EPGImport, skąd pobrać program telewizyjny (serwis epg.ovh, wersja EPG+). |
| `epgovh.channels.xml` | Lista kanałów: łączy nazwy kanałów z programu z kanałami w dekoderze, żeby program trafił we właściwe miejsce. |

Oba pliki kopiuje się na dekoder do folderu `/etc/epgimport/`.

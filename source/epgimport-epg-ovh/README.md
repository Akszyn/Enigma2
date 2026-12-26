# Źródło programu telewizyjnego epg.ovh EPG+ — pliki

Pliki dla dodatku EPGImport, który pobiera polski program telewizyjny z internetu. Pełny opis: [`plugins/epgimport.md`](../../plugins/epgimport.md).

| Plik | Do czego służy |
|---|---|
| `epgovh.sources.xml` | Mówi dodatkowi EPGImport, skąd pobrać program telewizyjny (serwis epg.ovh, wersja EPG+). |
| `epgovh.channels.xml` | Lista kanałów: łączy nazwy kanałów z programu z kanałami w dekoderze, żeby program trafił we właściwe miejsce. |

Oba pliki kopiuje się na dekoder do folderu `/etc/epgimport/`.

Lista obejmuje 51 kanałów polskiej telewizji naziemnej (DVB-T2): m.in. TVP1, TVP2, Polsat, TVN, TV4, TV Puls, TVN 7, TV6, Eska TV, Polo TV, TTV, kanały tematyczne TVP, informacyjne (m.in. Republika, wPolsce24, TVN24 HD) i sportowe (m.in. Polsat Sport, Eurosport, Eleven Sports). Wpis regionalny to TVP3 Szczecin — dla innego regionu trzeba go podmienić. Pełna lista kanałów jest w [`plugins/epgimport.md`](../../plugins/epgimport.md).

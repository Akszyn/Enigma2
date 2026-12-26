# PolishDVBT2EPGPlus — pliki

Lista polskich kanałów DVB-T2 dla programu EPG+ (epg.ovh). To nie jest wtyczka, tylko pliki dla wtyczki EPGImport, która pobiera program telewizyjny z internetu. Pełny opis: [`plugins/polishdvbt2epgplus.md`](../../plugins/polishdvbt2epgplus.md).

| Plik | Do czego służy |
|---|---|
| `polishdvbt2epgplus.sources.xml` | Mówi dodatkowi EPGImport, skąd pobrać program telewizyjny (serwis epg.ovh, wersja EPG+). |
| `polishdvbt2epgplus.channels.xml` | Lista kanałów: łączy nazwy kanałów z programu z kanałami w dekoderze, żeby program trafił we właściwe miejsce. |

Oba pliki kopiuje się na dekoder do folderu `/etc/epgimport/`.

Lista obejmuje 41 darmowych, niekodowanych kanałów polskiej telewizji naziemnej (DVB-T2): m.in. TVP1, TVP2, Polsat, TVN, TV4, TV Puls, TVN 7, TV6, Eska TV, Polo TV, TTV, kanały tematyczne TVP i informacyjne (m.in. Republika, wPolsce24, Polsat News Polityka). Kanałów kodowanych MUX-4 celowo nie ma. Wpis regionalny to TVP3 Szczecin — dla innego regionu trzeba go podmienić. Pełna lista kanałów jest w [`plugins/polishdvbt2epgplus.md`](../../plugins/polishdvbt2epgplus.md).

## Channels covered (English)

41 free-to-air Polish terrestrial (DVB-T2) channels, including TVP1, TVP2, Polsat, TVN, TV4, TV Puls, TVN 7, TV6, Eska TV, Polo TV, TTV, TVP thematic channels and news channels (e.g. Republika, wPolsce24, Polsat News Polityka). Encrypted MUX-4 channels are deliberately not included. The regional entry is TVP3 Szczecin — replace it with your own regional TVP3 elsewhere. Full list: [`plugins/polishdvbt2epgplus.md`](../../plugins/polishdvbt2epgplus.md) (Polish) and [`README.en.md`](../../README.en.md) (English).

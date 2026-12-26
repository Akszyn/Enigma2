# PolishDVBT2EPGPlus — lista kanałów DVB-T2 dla EPG+

To nie jest wtyczka, tylko lista kanałów: pliki, które mówią wtyczce **EPGImport**, jak połączyć polskie kanały naziemne DVB-T2 z programem EPG+ ze strony epg.ovh. Samą wtyczkę EPGImport instaluje się z listy dodatków dekodera.

## Co to robi

Dekoder pokazuje program telewizyjny: co leci teraz, co będzie później i opis audycji. Czasem ten program wysyłany razem z kanałami jest pusty albo bardzo krótki. Wtyczka EPGImport pobiera pełniejszy program z internetu i wpisuje go do dekodera, a ta lista kanałów mówi jej, który opis pasuje do którego kanału.

Dla polskich kanałów dobrze sprawdza się program EPG+ ze strony epg.ovh.

## Jakich kanałów dotyczy

Dołączona lista obejmuje **41 darmowych, niekodowanych kanałów** z polskiej telewizji naziemnej (DVB-T2):

- **Ogólne:** TVP1, TVP2, Polsat, TVN, TV4, TV Puls, TVN 7, PULS 2, TV6, Super Polsat, TTV, Antena HD, Stopklatka TV, Fokus TV, TV Trwam, Alfa TVP, TVP Polonia, Belsat TV
- **TVP tematyczne:** TVP Kultura, TVP Historia, TVP Sport, TVP Info, TVP ABC, TVP ABC 2, TVP Kobieta, TVP Dokument, TVP Rozrywka, TVP Nauka, TVP World, TVP Historia 2, TVP Kultura 2
- **Regionalny:** TVP3 Szczecin (dla innego regionu trzeba podmienić wpis na własny TVP3)
- **Muzyczne:** Eska TV, Polo TV
- **Informacyjne:** Nowa TV, WP, Newsmax Polska, Republika, wPolsce24, Wydarzenia 24, Polsat News Polityka (niekodowany kanał MUX-4)

Program pobierany jest z serwisu epg.ovh w wersji EPG+ (plik `pltv.gz`), bogatszej niż standardowy polski program XMLTV.

### Kanały MUX-4

Lista celowo obejmuje tylko darmowe, niekodowane kanały. Z MUX-4 jest na niej wyłącznie niekodowany Polsat News Polityka. Kodowane kanały pakietu Polsat Box „Sport i Informacje" (Polsat Sport 1 i 2, Eurosport 1 i 2, Eleven Sports 1 i 2, TVN Turbo, TVN Style, Polsat News, TVN24) mają dane w EPG+, ale nie ma ich na liście, bo bez abonamentu nie da się ich oglądać.

Kanały testowe i usługi HbbTV (np. TVP VOD, Polsat HbbTV, CDA Premium, Sklep Kapitan.pl) nie mają odpowiedników w EPG+, więc nie ma ich na liście.

## Jak włączyć

1. Zainstaluj dodatek EPGImport z listy dodatków w menu dekodera.
2. Wgraj dwa pliki z katalogu [`source/polishdvbt2epgplus/`](../source/polishdvbt2epgplus/) do folderu `/etc/epgimport/` na dekoderze. Można to zrobić z komputera przez sieć domową (Samba), tak jak kopiuje się pliki na dysk sieciowy.
3. Uruchom ponownie wygląd dekodera (restart GUI) albo cały dekoder.
4. Otwórz EPGImport, zaznacz źródło epg.ovh EPG+ i wybierz pobranie programu.

## Uwagi

- Dodatek może nie pokazywać się na liście wtyczek, jeśli w jego ustawieniach wyłączono pokazywanie. To nie znaczy, że go nie ma.
- Program przypisze się tylko do kanałów, które są wpisane w pliku z listą kanałów. Jeśli jakiegoś kanału brakuje, trzeba dopisać go do tego pliku.

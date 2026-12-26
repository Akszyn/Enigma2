# EPGImport — program telewizyjny z internetu

## Co to robi

Dekoder pokazuje program telewizyjny: co leci teraz, co będzie później i opis audycji. Czasem ten program wysyłany razem z kanałami jest pusty albo bardzo krótki. EPGImport pobiera pełniejszy program z internetu i wpisuje go do dekodera.

Dla polskich kanałów dobrze sprawdza się program EPG+ ze strony epg.ovh.

## Jakich kanałów dotyczy

Dołączona lista obejmuje **51 kanałów** z polskiej telewizji naziemnej (DVB-T2), m.in.:

- **Ogólne:** TVP1, TVP2, Polsat, TVN, TV4, TV Puls, TVN 7, PULS 2, TV6, Super Polsat, TTV, Antena HD, Stopklatka TV, Fokus TV, TV Trwam, Alfa TVP, TVP Polonia, Belsat TV
- **TVP tematyczne:** TVP Kultura, TVP Historia, TVP Sport, TVP Info, TVP ABC, TVP ABC 2, TVP Kobieta, TVP Dokument, TVP Rozrywka, TVP Nauka, TVP World, TVP Historia 2, TVP Kultura 2
- **Regionalny:** TVP3 Szczecin (dla innego regionu trzeba podmienić wpis na własny TVP3)
- **Muzyczne:** Eska TV, Polo TV
- **Informacyjne:** Nowa TV, WP, Newsmax Polska, Republika, wPolsce24, Wydarzenia 24, Polsat News HD, Polsat News Polityka, TVN24 HD
- **Sportowe i inne płatne:** Polsat Sport 1, Polsat Sport 2, Eurosport 1, Eurosport 2, Eleven Sports 1, Eleven Sports 2, TVN Turbo HD, TVN Style

Program pobierany jest z serwisu epg.ovh w wersji EPG+ (plik `pltv.gz`), bogatszej niż standardowy polski program XMLTV.

### Kanały MUX-4

Na MUX-4 jest niekodowany Polsat News Polityka oraz 10 kodowanych kanałów pakietu Polsat Box „Sport i Informacje": Polsat Sport 1 i 2, Eurosport 1 i 2, Eleven Sports 1 i 2, TVN Turbo, TVN Style, Polsat News i TVN24. Wszystkie mają dane w EPG+ i wszystkie są na powyższej liście. Łączniki wskazują jednak satelitarne odpowiedniki tych kanałów, a nie ich naziemne pozycje z MUX-4. Żeby program przypisał się do kanałów z anteny, trzeba dopisać ich naziemne referencje usług — zdobywa się je skanowaniem z włączonymi kanałami kodowanymi. Bez abonamentu Polsat Box tych kanałów i tak nie da się oglądać, więc to głównie kosmetyka listy.

Kanały testowe i usługi HbbTV (np. TVP VOD, Polsat HbbTV, CDA Premium, Sklep Kapitan.pl) nie mają odpowiedników w EPG+, więc nie ma ich na liście.

## Jak włączyć

1. Zainstaluj dodatek EPGImport z listy dodatków w menu dekodera.
2. Wgraj dwa pliki z katalogu [`source/epgimport-epg-ovh/`](../source/epgimport-epg-ovh/) do folderu `/etc/epgimport/` na dekoderze. Można to zrobić z komputera przez sieć domową (Samba), tak jak kopiuje się pliki na dysk sieciowy.
3. Uruchom ponownie wygląd dekodera (restart GUI) albo cały dekoder.
4. Otwórz EPGImport, zaznacz źródło epg.ovh EPG+ i wybierz pobranie programu.

## Uwagi

- Dodatek może nie pokazywać się na liście wtyczek, jeśli w jego ustawieniach wyłączono pokazywanie. To nie znaczy, że go nie ma.
- Program przypisze się tylko do kanałów, które są wpisane w pliku z listą kanałów. Jeśli jakiegoś kanału brakuje, trzeba dopisać go do tego pliku.

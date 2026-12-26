# EPGImport — program telewizyjny z internetu

## Co to robi

Dekoder pokazuje program telewizyjny: co leci teraz, co będzie później i opis audycji. Czasem ten program wysyłany razem z kanałami jest pusty albo bardzo krótki. EPGImport pobiera pełniejszy program z internetu i wpisuje go do dekodera.

Dla polskich kanałów dobrze sprawdza się program EPG+ ze strony epg.ovh.

## Jak włączyć

1. Zainstaluj dodatek EPGImport z listy dodatków w menu dekodera.
2. Wgraj dwa pliki z katalogu [`source/epgimport-epg-ovh/`](../source/epgimport-epg-ovh/) do folderu `/etc/epgimport/` na dekoderze. Można to zrobić z komputera przez sieć domową (Samba), tak jak kopiuje się pliki na dysk sieciowy.
3. Uruchom ponownie wygląd dekodera (restart GUI) albo cały dekoder.
4. Otwórz EPGImport, zaznacz źródło epg.ovh EPG+ i wybierz pobranie programu.

## Uwagi

- Dodatek może nie pokazywać się na liście wtyczek, jeśli w jego ustawieniach wyłączono pokazywanie. To nie znaczy, że go nie ma.
- Program przypisze się tylko do kanałów, które są wpisane w pliku z listą kanałów. Jeśli jakiegoś kanału brakuje, trzeba dopisać go do tego pliku.

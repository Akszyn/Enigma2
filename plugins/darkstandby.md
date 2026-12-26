# DarkStandby — ciemny dekoder nocą

## Co to robi

Wiele dekoderów w trybie czuwania świeci wyświetlaczem i diodą, co przeszkadza w sypialni. Ten dodatek nocą wyłącza i wyświetlacz, i diodę całkowicie. Rano wszystko wraca do normy samo.

- Noc liczy z zachodu i wschodu słońca, ale nie wcześniej niż o 17:00 i nie później niż do 7:00.
- Działa tylko w czuwaniu. Gdy oglądasz telewizję, wyświetlacz świeci normalnie, także w środku nocy.
- Nie potrzebuje internetu — godziny wschodu i zachodu liczy sam.

## Na czym bazuje

Pomysł pochodzi z wtyczki **NighttimeDisplay** autorstwa Deseterala. Kod został napisany od nowa i uproszczony: oryginalna wtyczka miała sztywne godziny, błędną obsługę przejścia przez północ i nie była sprawdzona na OpenATV 8 ani Octagonie SF8008. DarkStandby liczy noc z zachodu i wschodu słońca (z ograniczeniem 17:00–7:00), działa tylko w czuwaniu i gasi zarówno wyświetlacz, jak i diodę LED.

## Wersje

- **1.2** (plik w [`packages/`](../packages/)) — wersja normalna do codziennego użytku.
- **1.1** — wariant testowy z wymuszoną nocą (do sprawdzenia diody LED); nie jest dołączony do tego repo jako osobny pakiet.

## Jak włączyć

Najprościej: pobierz gotowy pakiet **1.2** z katalogu [`packages/`](../packages/) i wgraj go na dekoder przez stronę dekodera (OpenWebif, zakładka Packages). Pliki do ręcznej instalacji są w katalogu [`source/darkstandby/`](../source/darkstandby/).

1. Skopiuj plik `plugin.py` na dekoder do folderu `/usr/lib/enigma2/python/Plugins/Extensions/DarkStandby/`. Można to zrobić z komputera przez sieć domową (Samba). Zamiast kopiowania ręcznie można uruchomić na dekoderze skrypt `install.sh`, który pobiera `plugin.py` z tego repozytorium GitHub.
2. Uruchom ponownie wygląd dekodera (restart GUI) albo cały dekoder.
3. Wieczorem przełącz dekoder w czuwanie i sprawdź, czy wyświetlacz i dioda zgasły. Może to potrwać do minuty.

Sprawdzone na dekoderze Octagon SF8008 z systemem OpenATV. Miejsce do liczenia wschodu i zachodu słońca jest ustawione na Szczecin — mieszkając gdzie indziej, zmień współrzędne na początku pliku `plugin.py`.

## Jak usunąć

Usuń z dekodera folder `/usr/lib/enigma2/python/Plugins/Extensions/DarkStandby` i uruchom dekoder ponownie.

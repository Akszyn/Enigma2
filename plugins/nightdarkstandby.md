# NightDarkStandby — ciemny dekoder nocą

## Co to robi

Wiele dekoderów w trybie czuwania świeci wyświetlaczem i diodą, co przeszkadza w sypialni. Ten dodatek nocą wyłącza i wyświetlacz, i diodę całkowicie. Rano wszystko wraca do normy samo.

- Noc liczy z zachodu i wschodu słońca, ale nie wcześniej niż o 17:00 i nie później niż do 7:00.
- Działa tylko w czuwaniu. Gdy oglądasz telewizję, wyświetlacz świeci normalnie, także w środku nocy.
- Nie potrzebuje internetu — godziny wschodu i zachodu liczy sam.

## Na czym bazuje

Pomysł pochodzi z wtyczki **NighttimeDisplay** autorstwa Deseterala. Kod został napisany od nowa i uproszczony: oryginalna wtyczka miała sztywne godziny, błędną obsługę przejścia przez północ i nie była sprawdzona na OpenATV 8 ani Octagonie SF8008. NightDarkStandby liczy noc z zachodu i wschodu słońca (z ograniczeniem 17:00–7:00), działa tylko w czuwaniu i gasi zarówno wyświetlacz, jak i diodę LED.

## Wersje

- **1.2** (plik w [`packages/`](../packages/)) — wersja normalna do codziennego użytku.
- **1.1-test** (plik `nightdarkstandby_1.1-test_all.ipk` w [`packages/`](../packages/)) — wariant testowy z wymuszoną nocą niezależnie od pory dnia, do sprawdzenia, czy wyświetlacz i dioda gasną w czuwaniu. Kod źródłowy: [`source/nightdarkstandby/plugin-test.py`](../source/nightdarkstandby/plugin-test.py). Po teście zainstaluj wersję normalną 1.2 i zrestartuj GUI, inaczej dekoder będzie ciemny w czuwaniu także w dzień.

## Jak włączyć

Najprościej: pobierz gotowy pakiet **1.2** z katalogu [`packages/`](../packages/) i wgraj go na dekoder przez stronę dekodera (OpenWebif, zakładka Packages). Pliki do ręcznej instalacji są w katalogu [`source/nightdarkstandby/`](../source/nightdarkstandby/).

1. Skopiuj plik `plugin.py` na dekoder do folderu `/usr/lib/enigma2/python/Plugins/Extensions/NightDarkStandby/`. Można to zrobić z komputera przez sieć domową (Samba). Zamiast kopiowania ręcznie można uruchomić na dekoderze skrypt `install.sh`, który pobiera `plugin.py` z tego repozytorium GitHub.
2. Uruchom ponownie wygląd dekodera (restart GUI) albo cały dekoder.
3. Wieczorem przełącz dekoder w czuwanie i sprawdź, czy wyświetlacz i dioda zgasły. Może to potrwać do minuty.

Sprawdzone na dekoderze Octagon SF8008 z systemem OpenATV.

## Przygotowane dla Szczecina

Wtyczka jest przygotowana dla **Szczecina** — wschód i zachód słońca liczy dla współrzędnych tego miasta. Dla innego miasta zmień jedną linijkę na początku pliku `plugin.py`:

```python
LAT, LON = 53.43, 14.55          # Szczecin
```

Wpisz szerokość i długość geograficzną swojego miasta (np. Warszawa: `52.23, 21.01`, Kraków: `50.06, 19.94`, Gdańsk: `54.35, 18.65`, Poznań: `52.41, 16.93`, Wrocław: `51.11, 17.04`). Przy okazji możesz zmienić ramy godzinowe w następnej linijce (`START_HOUR, END_HOUR = 17, 7`). Po zmianie zrestartuj GUI dekodera.

## Jak usunąć

Usuń z dekodera folder `/usr/lib/enigma2/python/Plugins/Extensions/NightDarkStandby` i uruchom dekoder ponownie.

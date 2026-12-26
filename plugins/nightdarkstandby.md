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
- **1.1-test** (plik `nightdarkstandby-test.ipk` w [`packages/`](../packages/)) — wariant testowy z wymuszoną nocą niezależnie od pory dnia, do sprawdzenia, czy wyświetlacz i dioda gasną w czuwaniu. Kod źródłowy: [`source/nightdarkstandby/plugin-test.py`](../source/nightdarkstandby/plugin-test.py). Po teście zainstaluj wersję normalną 1.2 i zrestartuj GUI, inaczej dekoder będzie ciemny w czuwaniu także w dzień.

## Jak wgrać i skonfigurować

### Krok 1: sprawdź wersją testową (zalecane)

Wersja testowa wymusza noc niezależnie od pory dnia, więc od razu widać, czy wyświetlacz i dioda gasną na Twoim dekoderze.

1. Pobierz na telefon plik `nightdarkstandby-test.ipk` z katalogu [`packages/`](../packages/).
2. Otwórz w telefonie stronę dekodera (OpenWebif) i zakładkę **Packages**. Jeśli nie ma opcji wgrywania plików, włącz ją w ustawieniach wtyczki OpenWebif na dekoderze (opcja wgrywania pakietów .ipk), zapisz i odśwież stronę.
3. Wybierz pobrany plik i zainstaluj go.
4. Uruchom ponownie wygląd dekodera (restart GUI) albo cały dekoder.
5. Przełącz dekoder w zwykłe czuwanie (nie głębokie) i poczekaj do minuty. Wyświetlacz i dioda powinny zgasnąć całkowicie. Po włączeniu dekodera jasność ma wrócić do normy.

Jeśli dioda dalej świeci, nie instaluj wersji normalnej — najpierw trzeba ustalić przyczynę (np. inny model dekodera).

### Krok 2: wgraj wersję normalną

1. Pobierz na telefon plik `nightdarkstandby_1.2_all.ipk` z katalogu [`packages/`](../packages/).
2. Zainstaluj go tak samo przez OpenWebif, zakładka **Packages** — zastąpi wersję testową.
3. Zrestartuj GUI dekodera. Bez restartu wersja testowa dalej gasiłaby dekoder w czuwaniu także w dzień.

Od teraz dekoder w czuwaniu gaśnie sam po zachodzie słońca (nie wcześniej niż o 17:00) i wraca do normalnej jasności po wschodzie słońca (nie później niż o 7:00). Gdy oglądasz telewizję, wyświetlacz świeci normalnie także w środku nocy.

### Krok 3: ustaw jasność na dzień

Wtyczka przywraca rano taką jasność czuwania, jaką masz ustawioną w dekoderze. Jeśli wcześniej ustawiłeś jasność wyświetlacza w czuwaniu na 0, żeby nie świecił nocą, podnieś ją teraz do normalnej wartości w ustawieniach wyświetlacza dekodera — inaczej wyświetlacz będzie ciemny w czuwaniu także w dzień i będzie to wyglądało jak błąd wtyczki.

### Konfiguracja: miasto i godziny

Wtyczka jest przygotowana dla Szczecina (szczegóły niżej). Inne miasto albo inne ramy godzinowe ustawiasz w pliku `plugin.py` na dekoderze (`/usr/lib/enigma2/python/Plugins/Extensions/NightDarkStandby/plugin.py`), edytując go np. przez Sambę z komputera. Po każdej zmianie zrestartuj GUI.

### Instalacja ręczna (bez pakietu)

Pliki są w katalogu [`source/nightdarkstandby/`](../source/nightdarkstandby/).

1. Skopiuj `plugin.py` i `__init__.py` na dekoder do folderu `/usr/lib/enigma2/python/Plugins/Extensions/NightDarkStandby/` (z komputera przez sieć domową, Samba). Zamiast kopiowania ręcznie można uruchomić na dekoderze skrypt `install.sh`, który pobiera `plugin.py` z tego repozytorium GitHub.
2. Zrestartuj GUI albo cały dekoder.
3. Sprawdź wieczorem w czuwaniu, czy wyświetlacz i dioda zgasły (może potrwać do minuty).

Sprawdzone na dekoderze Octagon SF8008 z systemem OpenATV.

## Przygotowane dla Szczecina

Wtyczka jest przygotowana dla **Szczecina** — wschód i zachód słońca liczy dla współrzędnych tego miasta. Dla innego miasta zmień jedną linijkę na początku pliku `plugin.py`:

```python
LAT, LON = 53.43, 14.55          # Szczecin
```

Wpisz szerokość i długość geograficzną swojego miasta (np. Warszawa: `52.23, 21.01`, Kraków: `50.06, 19.94`, Gdańsk: `54.35, 18.65`, Poznań: `52.41, 16.93`, Wrocław: `51.11, 17.04`). Przy okazji możesz zmienić ramy godzinowe w następnej linijce (`START_HOUR, END_HOUR = 17, 7`). Po zmianie zrestartuj GUI dekodera.

## Jak usunąć

Usuń z dekodera folder `/usr/lib/enigma2/python/Plugins/Extensions/NightDarkStandby` i uruchom dekoder ponownie.

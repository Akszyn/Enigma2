# NightDarkStandby — przyciemnianie i gaszenie wyświetlacza dekodera nocą (Enigma2 display dimmer)

## Co to robi

Wiele dekoderów w trybie czuwania świeci wyświetlaczem i diodą, co przeszkadza w sypialni. Ten dodatek nocą wyłącza i wyświetlacz, i diodę całkowicie. Rano wszystko wraca do normy samo.

- Noc liczy z zachodu i wschodu słońca, ale nie wcześniej niż o 17:00 i nie później niż do 7:00.
- Działa tylko w czuwaniu. Gdy oglądasz telewizję, wyświetlacz świeci normalnie, także w środku nocy.
- Nie potrzebuje internetu — godziny wschodu i zachodu liczy sam.

## Na czym bazuje

Pomysł pochodzi z wtyczki **NighttimeDisplay** autorstwa Deseterala. Kod został napisany od nowa i uproszczony: oryginalna wtyczka miała sztywne godziny, błędną obsługę przejścia przez północ i nie była sprawdzona na OpenATV 8 ani Octagonie SF8008. NightDarkStandby liczy noc z zachodu i wschodu słońca (z ograniczeniem 17:00–9:00), działa tylko w czuwaniu i gasi zarówno wyświetlacz, jak i diodę LED.

## Wersje

- **1.0** (plik w [`packages/`](../packages/)) — wersja normalna do codziennego użytku.
- **1.0-test** (plik `nightdarkstandby-test.ipk` w [`packages/`](../packages/)) — wariant testowy z wymuszoną nocą niezależnie od pory dnia, do sprawdzenia, czy wyświetlacz i dioda gasną w czuwaniu. Kod źródłowy: [`source/nightdarkstandby/plugin-test.py`](../source/nightdarkstandby/plugin-test.py). Po teście zainstaluj wersję normalną 1.0 i zrestartuj GUI, inaczej dekoder będzie ciemny w czuwaniu także w dzień.

## Jak wgrać i skonfigurować przez komputer

Wszystko robisz z komputera w sieci domowej — nie trzeba nic wpisywać pilotem. Dekoder ma być włączony i podłączony do tej samej sieci co komputer.

### Krok 1: sprawdź wersją testową (zalecane)

Wersja testowa wymusza noc niezależnie od pory dnia, więc od razu widać, czy wyświetlacz i dioda gasną na Twoim dekoderze.

1. Pobierz z katalogu [`packages/`](../packages/) plik `nightdarkstandby-test.ipk` na komputer.
2. W przeglądarce na komputerze otwórz stronę dekodera (OpenWebif) — adres IP dekodera w sieci domowej, np. `http://192.168.1.114`. Adres znajdziesz w menu dekodera w ustawieniach sieci albo na liście urządzeń routera.
3. Wejdź w zakładkę **Packages**. Jeśli nie ma opcji wgrywania plików, włącz ją w ustawieniach wtyczki OpenWebif na dekoderze (opcja wgrywania pakietów .ipk), zapisz i odśwież stronę.
4. Wybierz pobrany plik z dysku komputera i zainstaluj go.
5. Uruchom ponownie wygląd dekodera (restart GUI) albo cały dekoder — można to zrobić z pilota albo z OpenWebif.
6. Przełącz dekoder w zwykłe czuwanie (nie głębokie) i poczekaj do minuty. Wyświetlacz i dioda powinny zgasnąć całkowicie. Po włączeniu dekodera jasność ma wrócić do normy.

Jeśli dioda dalej świeci, nie instaluj wersji normalnej — najpierw trzeba ustalić przyczynę (np. inny model dekodera).

### Krok 2: wgraj wersję normalną

1. Pobierz na komputer plik `nightdarkstandby-plugin_1.1_all.ipk` z katalogu [`packages/`](../packages/).
2. Zainstaluj go tak samo przez OpenWebif, zakładka **Packages** — zastąpi wersję testową.
3. Zrestartuj GUI dekodera. Bez restartu wersja testowa dalej gasiłaby dekoder w czuwaniu także w dzień.

Od teraz dekoder w czuwaniu gaśnie sam po zachodzie słońca (nie wcześniej niż o 17:00) i wraca do normalnej jasności po wschodzie słońca (nie później niż o 7:00). Gdy oglądasz telewizję, wyświetlacz świeci normalnie także w środku nocy.

### Krok 3: ustaw jasność na dzień

Wtyczka przywraca rano taką jasność czuwania, jaką masz ustawioną w dekoderze. Jeśli wcześniej ustawiłeś jasność wyświetlacza w czuwaniu na 0, żeby nie świecił nocą, podnieś ją teraz do normalnej wartości w ustawieniach wyświetlacza dekodera — inaczej wyświetlacz będzie ciemny w czuwaniu także w dzień i będzie to wyglądało jak błąd wtyczki.

### Konfiguracja: miasto i godziny (z komputera)

Wtyczka jest przygotowana dla Szczecina (szczegóły niżej). Inne miasto albo inne ramy godzinowe zmieniasz, edytując plik `plugin.py` na dekoderze prosto z komputera:

1. W Eksploratorze plików (Windows) albo Finderze (Mac) otwórz dekoder w sieci domowej, np. `\\192.168.1.114` (adres IP Twojego dekodera). Dekoder udostępnia swoje foldery przez Sambę.
2. Wejdź do folderu wtyczki: `Configuration` to `/etc`, a wtyczki leżą w `usr/lib/enigma2/python/Plugins/Extensions/NightDarkStandby/` — dokładna ścieżka zależy od tego, co dekoder udostępnia; szukaj folderu `NightDarkStandby` z plikiem `plugin.py`.
3. Otwórz `plugin.py` w edytorze tekstu i zmień linijki `LAT, LON` (miasto) albo `START_HOUR, END_HOUR` (ramy godzinowe). Zapisz plik.
4. Zrestartuj GUI dekodera, żeby wczytał zmiany.

### Instalacja ręczna przez komputer (bez pakietu)

Pliki są w katalogu [`source/nightdarkstandby/`](../source/nightdarkstandby/).

1. Pobierz `plugin.py` (albo `plugin-test.py` do testu, zapisany jako `plugin.py`) i `__init__.py` na komputer.
2. Przez Sambę (jak wyżej) skopiuj je na dekoder do folderu `/usr/lib/enigma2/python/Plugins/Extensions/NightDarkStandby/`. Jeśli folderu nie ma, utwórz go.
3. Zrestartuj GUI albo cały dekoder.
4. Sprawdź w czuwaniu, czy wyświetlacz i dioda zgasły (może potrwać do minuty).

Sprawdzone na dekoderze Octagon SF8008 z systemem OpenATV.

### Instalacja jedną komendą (SSH)

Jeśli wolisz terminal, zaloguj się na dekoder przez SSH z komputera i wklej jedną linijkę. Wersja normalna:

```sh
wget -O /tmp/nightdarkstandby-plugin_1.1_all.ipk https://raw.githubusercontent.com/Akszyn/Enigma2/main/packages/nightdarkstandby-plugin_1.1_all.ipk && opkg install /tmp/nightdarkstandby-plugin_1.1_all.ipk && reboot
```

Wersja testowa (wymusza noc przez całą dobę, do sprawdzenia gaszenia wyświetlacza i diody):

```sh
wget -O /tmp/nightdarkstandby-test.ipk https://raw.githubusercontent.com/Akszyn/Enigma2/main/packages/nightdarkstandby-test.ipk && opkg install /tmp/nightdarkstandby-test.ipk && reboot
```

Jeśli pobieranie przez `wget` wysypie się błędem HTTPS, użyj tej samej linijki z `curl -L -o` zamiast `wget -O`. Po teście zainstaluj wersję normalną i zrestartuj GUI, inaczej dekoder będzie ciemny w czuwaniu także w dzień.

## Przygotowane dla Szczecina

Wtyczka jest przygotowana dla **Szczecina** — wschód i zachód słońca liczy dla współrzędnych tego miasta. Dla innego miasta zmień jedną linijkę na początku pliku `plugin.py`:

```python
LAT, LON = 53.43, 14.55          # Szczecin
```

Wpisz szerokość i długość geograficzną swojego miasta (np. Warszawa: `52.23, 21.01`, Kraków: `50.06, 19.94`, Gdańsk: `54.35, 18.65`, Poznań: `52.41, 16.93`, Wrocław: `51.11, 17.04`). Przy okazji możesz zmienić ramy godzinowe w następnej linijce (`START_HOUR, END_HOUR = 17, 9`). Po zmianie zrestartuj GUI dekodera.

## Jak usunąć

Usuń z dekodera folder `/usr/lib/enigma2/python/Plugins/Extensions/NightDarkStandby` i uruchom dekoder ponownie.

## Dane techniczne

- Pakiet `nightdarkstandby-plugin_1.1_all.ipk` waży około 2,1 KB, kod to około 95 linijek Pythona, bez zależności.
- Działa wewnątrz Enigma2, bez osobnego procesu i bez połączenia sieciowego.
- Budzi się co 30 sekund i sprawdza godzinę oraz stan czuwania; poza tym nie obciąża dekodera.
- Harmonogram: zachód–wschód słońca dla Szczecina, z ograniczeniem 17:00–9:00, tylko w czuwaniu.
- Gasi wyświetlacz i diodę LED; po obudzeniu przywraca normalną jasność.
- Przetestowana na Octagonie SF8008 z OpenATV: wyświetlacz i dioda LED gasną w czuwaniu (Python 3).

## Słowa kluczowe / Keywords

przyciemnianie wyświetlacza dekodera, gaszenie wyświetlacza nocą, wyłączanie diody LED w czuwaniu, świecący wyświetlacz w nocy, tryb nocny dekodera, ciemne czuwanie, jasność wyświetlacza, front panel, zachód i wschód słońca, Szczecin, Enigma2 plugin, OpenATV plugin, Octagon SF8008, display dimming, front display off at night, standby LED off, night mode, dark standby, sunset sunrise, display brightness, VFD, OLED brightness.

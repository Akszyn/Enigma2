# DecoderControl — sterowanie dekoderem z Home Assistant (przyciski restartu, slot, kamera)

## Co to robi

Jeśli masz w domu Home Assistant, ten dodatek pozwala sterować dekoderem
prosto z niego, bez pilota:

- **restart GUI** — restart samego interfejsu Enigma2 (pomaga, gdy obraz
  albo menu się zawiesi, a dekoder dalej działa),
- **restart dekodera** — pełne ponowne uruchomienie,
- **przełączenie slotu** — zmiana slotu startowego (np. ze stabilnego
  obrazu na drugi) połączona z restartem,
- **kamera** — obraz bieżącego kanału w Home Assistant, z wyborem trybu:
  Pełny strumień (najlepsza jakość), Transkodowany (zwykła karta kamery
  w Home Assistant, opóźnienie kilka sekund) albo Tylko zdjęcia.

To osobna wtyczka od
[DecoderMonitoring](decodermonitoring.md), który tylko pokazuje odczyty
dekodera (temperatura, obciążenie, sygnał) i niczego w nim nie zmienia.
DecoderControl robi odwrotnie: nie pokazuje odczytów, tylko wykonuje
polecenia. Mogą działać razem na tym samym dekoderze.
Dziennik zmian: [decodercontrol-changelog.md](decodercontrol-changelog.md).

## Na czym bazuje

Nie bazuje na żadnej innej wtyczce — została napisana od zera. Program
jest prosty i nie potrzebuje dodatkowych bibliotek: słucha na porcie
8089 w sieci lokalnej, a dekoder ogłasza się przez Avahi
(`_decodercontrol._tcp`), więc Home Assistant może go sam wykryć.

## Jak wgrać i skonfigurować

### Instalacja jedną komendą z feeda (SSH)

Połącz się z dekoderem przez SSH z komputera (albo otwórz terminal
w OpenWebif) i wklej jedną linijkę — dodaje feed, odświeża listę
pakietów i instaluje wtyczkę:

```sh
echo "src/gz akszyn https://akszyn.github.io/Enigma2/feed" > /etc/opkg/akszyn-feed.conf && opkg update && opkg install decodercontrol
```

Po dodaniu feeda wtyczka pojawia się też w menu instalacji wtyczek
OpenATV, a aktualizacje przychodzą z aktualizacją systemu — instrukcja
feeda: [feed/README.md](../feed/README.md). Instalator sam utworzy plik
ustawień `/etc/decodercontrol.conf` i ustawi jego prawa na `600`.
Przy aktualizacji instalator nie nadpisze istniejącego pliku ustawień.

Albo ręcznie przez komputer: pobierz plik `decodercontrol_1.2_all.ipk`
z katalogu [`packages/`](../packages/), w przeglądarce otwórz stronę
dekodera, np. `http://<adres-IP-dekodera>` (wpisz adres IP swojego
dekodera), zaloguj się, wejdź w zakładkę **Packages** i zainstaluj
pobrany plik. Jeśli nie ma opcji wgrywania plików, włącz ją
w ustawieniach wtyczki OpenWebif na dekoderze, zapisz i odśwież stronę.

### Ustawienia

Na dekoderze otwórz listę wtyczek i wybierz **DecoderControl**.

## Obraz kamery (wersja 1.2)

Aktualna wersja wtyczki to **1.2**. Tryby obrazu to: **Pełny strumień**,
**Transkodowany** (zwykła karta kamery w Home Assistant, opóźnienie kilka
sekund) oraz **Tylko zdjęcia**. Jakość transkodowania można ustawić na
**HD 720p 2 Mb/s** albo **SD 576p 1 Mb/s**. Transkodowanie włącza się samo
przy instalacji wtyczki. Obraz jest dostępny przez stabilny adres
`/live.ts` — karta sama przełącza kanał, więc adres nie zmienia się przy
zmianie kanału.
Ustawisz tam pilotem:

- **Włączone** — czy sterowanie z Home Assistant ma działać,
- **Port HTTP** — zwykle zostaw `8089`,
- **Obraz do Home Assistant** — Pełny strumień, Transkodowany albo
  Tylko zdjęcia.

Zapisz zielonym przyciskiem; usługa sama się zrestartuje. Możesz też
edytować plik ustawień przez komputer: w terminalu dekodera (SSH albo
terminal OpenWebif) wpisz:

```sh
nano /etc/decodercontrol.conf
```

Zapis: Ctrl+O, Enter, wyjście: Ctrl+X.

### Sprawdź, czy działa

W przeglądarce na komputerze otwórz
`http://<adres-IP-dekodera>:8089/status.json` — powinna pokazać się
lista slotów i bieżący kanał. W Home Assistant dodaj integrację
DecoderControl z adresem dekodera (albo poczekaj, aż wykryje go sama
przez Avahi); pojawią się przyciski restartu GUI, restartu dekodera
i przełączenia slotu oraz kamera z bieżącym kanałem.

## Jak usunąć

Odinstaluj pakiet w menedżerze oprogramowania dekodera albo jedną
komendą przez SSH:

```sh
opkg remove decodercontrol
```

Potem zrestartuj dekoder. Plik ustawień `/etc/decodercontrol.conf`
możesz usunąć ręcznie przez Sambę albo komendą
`rm /etc/decodercontrol.conf`.

## Uwagi

- Wtyczka przyjmuje polecenia tylko z sieci lokalnej i nie ma hasła —
  **nie wystawiaj portu 8089 do internetu** (nie przekierowuj go na
  routerze). Każdy w Twojej sieci domowej może zrestartować dekoder.
- Przełączenie slotu od razu restartuje dekoder na wybrany slot.
  Używaj tylko slotów, na których masz działający obraz.
- Restart GUI trwa kilkanaście sekund; w tym czasie obraz zniknie
  z telewizora, ale nagrania i ustawienia zostają.
- Przy pierwszym uruchomieniu po aktualizacji wtyczka pokazuje raz
  ekran „co nowego”.

## Dane techniczne

- Pakiet `decodercontrol_1.2_all.ipk`, bez zależności poza Pythonem 3
  z obrazu.
- `GET /status.json` podaje dostępne sloty, bieżący kanał i tryb
  obrazu; `POST /control?action=restart_gui`, `?action=reboot` albo
  `?action=switch_slot&slot=<numer>` wykonuje polecenie. Inne akcje są
  odrzucane.
- Usługa Avahi: typ `_decodercontrol._tcp`, port 8089. Jeśli zapis
  usługi Avahi się nie uda, program działa dalej — trzeba wtedy wpisać
  adres dekodera w Home Assistant ręcznie.
- Przygotowana dla Octagona SF8008 z OpenATV 8.0.1.

## Słowa kluczowe / Keywords

sterowanie dekoderem, restart dekodera z Home Assistant, restart GUI
Enigma2, przełączenie slotu, kamera z dekodera, obraz kanału w Home
Assistant, przyciski Home Assistant, Avahi, wykrywanie dekodera,
Enigma2 plugin, OpenATV plugin, Octagon SF8008, receiver control,
restart receiver, restart GUI, switch slot, multiboot slot, camera
stream, Home Assistant buttons, settings screen.

# PolishDVBT2EPGPlus — program telewizyjny EPG dla polskich kanałów DVB-T2 (lista kanałów i picony)

To nie jest wtyczka, tylko lista kanałów: dwa pliki XML, które mówią wtyczce **EPGImport**, jak połączyć polskie kanały naziemne DVB-T2 z programem EPG+ ze strony epg.ovh. Samą wtyczkę EPGImport instaluje się osobno z listy dodatków dekodera.

## Co to robi

Dekoder pokazuje program telewizyjny: co leci teraz, co będzie później i opis audycji. Program wysyłany razem z kanałami bywa pusty albo bardzo krótki. EPGImport pobiera pełniejszy program z internetu i wpisuje go do dekodera, a PolishDVBT2EPGPlus mówi mu, który opis pasuje do którego kanału.

Źródłem jest EPG+ z serwisu epg.ovh (plik `pltv.gz`), bogatsze niż standardowy polski program XMLTV, m.in. o oceny i kategorie, jeśli skórka dekodera je pokazuje.

## Jakich kanałów dotyczy

Lista obejmuje **41 darmowych, niekodowanych kanałów** polskiej telewizji naziemnej DVB-T2:

- **Ogólne:** TVP1, TVP2, Polsat, TVN, TV4, TV Puls, TVN 7, PULS 2, TV6, Super Polsat, TTV, Antena HD, Stopklatka TV, Fokus TV, TV Trwam, Alfa TVP, TVP Polonia, Belsat TV
- **TVP tematyczne:** TVP Kultura, TVP Historia, TVP Sport, TVP Info, TVP ABC, TVP ABC 2, TVP Kobieta, TVP Dokument, TVP Rozrywka, TVP Nauka, TVP World, TVP Historia 2, TVP Kultura 2
- **Regionalny:** TVP3 Szczecin (dla innego regionu trzeba podmienić wpis na własny TVP3)
- **Muzyczne:** Eska TV, Polo TV
- **Informacyjne:** Nowa TV, WP, Newsmax Polska, Republika, wPolsce24, Wydarzenia 24, Polsat News Polityka

Z MUX-4 na liście jest wyłącznie niekodowany Polsat News Polityka. Kodowane kanały pakietu Polsat Box „Sport i Informacje” (Polsat Sport 1 i 2, Eurosport 1 i 2, Eleven Sports 1 i 2, TVN Turbo, TVN Style, Polsat News, TVN24) mają dane w EPG+, ale celowo nie ma ich na liście, bo bez abonamentu nie da się ich oglądać.

Kanały testowe i usługi HbbTV (np. TVP VOD, Polsat HbbTV, CDA Premium, Sklep Kapitan.pl) nie mają odpowiedników w EPG+, więc również nie ma ich na liście.

## Instalacja

### Najprościej: gotowa instalka

W folderze [`packages/`](../packages/) jest gotowa instalka [`polishdvbt2epgplus_1.0_all.ipk`](../packages/polishdvbt2epgplus_1.0_all.ipk). Robi wszystko naraz: kopiuje oba pliki XML do `/etc/epgimport/`, kopiuje picony wszystkich 41 kanałów do pamięci dekodera (`/usr/share/enigma2/picon`, bez pendrive) i zaznacza źródło „EPG+ z epg.ovh” w EPGImport, nie kasując innych zaznaczonych źródeł. Sam program telewizyjny pobiera potem EPGImport z internetu przy imporcie ręcznym albo automatycznym.

**Główna metoda: dekoder pobiera instalke sam z GitHuba.** Najpierw zainstaluj wtyczkę EPGImport (krok 1 poniżej). Potem zaloguj się do dekodera przez SSH (w miejsce `<adres-IP-dekodera>` wpisz adres swojego dekodera z ustawień sieci):

```powershell
ssh root@<adres-IP-dekodera>
```

A po zalogowaniu, już na dekoderze, wklej jedną linijkę:

```sh
wget -O /tmp/polishdvbt2epgplus_1.0_all.ipk https://raw.githubusercontent.com/Akszyn/Enigma2/main/packages/polishdvbt2epgplus_1.0_all.ipk && opkg install /tmp/polishdvbt2epgplus_1.0_all.ipk && reboot
```

Dekoder pobierze instalke prosto z tego repozytorium, zainstaluje ją i sam się zrestartuje. Hasło root podajesz tylko raz, przy logowaniu. Po restarcie uruchom import w ustawieniach EPGImport (sekcja Konfiguracja); źródło będzie już zaznaczone, więc pomijasz krok 2 i ręczne zaznaczanie źródła. Po Flash Online powtarzasz tę samą linijkę.

Jeśli pobieranie przez `wget` wysypie się błędem HTTPS (na niektórych obrazach `wget` ma słabą obsługę HTTPS), użyj tej samej linijki z `curl` zamiast `wget`:

```sh
curl -L -o /tmp/polishdvbt2epgplus_1.0_all.ipk https://raw.githubusercontent.com/Akszyn/Enigma2/main/packages/polishdvbt2epgplus_1.0_all.ipk && opkg install /tmp/polishdvbt2epgplus_1.0_all.ipk && reboot
```

Alternatywnie wgraj instalke z dysku komputera. Z komputera z Windows dwiema komendami w PowerShell (instalka pobrana do folderu Pobrane, w miejsce `<adres-IP-dekodera>` wpisz adres swojego dekodera z ustawień sieci):

```powershell
scp "$env:USERPROFILE\Downloads\polishdvbt2epgplus_1.0_all.ipk" root@<adres-IP-dekodera>:/tmp/
ssh root@<adres-IP-dekodera> "opkg install /tmp/polishdvbt2epgplus_1.0_all.ipk && reboot"
```

Pierwsza komenda wysyła plik z dysku komputera na dekoder, druga instaluje go i restartuje dekoder — restart wykona się tylko, jeśli instalacja przejdzie bez błędu. Hasło root trzeba podać przy każdej komendzie; podczas wpisywania nic nie widać. Jeśli pojawi się ostrzeżenie `REMOTE HOST IDENTIFICATION HAS CHANGED` (dekoder ma nowy klucz SSH po wgraniu systemu), wykonaj najpierw `ssh-keygen -R <adres-IP-dekodera>`, powtórz obie komendy i przy pytaniu o nowy klucz wpisz `yes`.

Alternatywnie wszystko jedną komendą do wklejenia w PowerShell:

```powershell
scp "$env:USERPROFILE\Downloads\polishdvbt2epgplus_1.0_all.ipk" root@<adres-IP-dekodera>:/tmp/; if ($?) { ssh root@<adres-IP-dekodera> "opkg install /tmp/polishdvbt2epgplus_1.0_all.ipk && reboot" }
```

Wysyła plik, a jeśli wysyłka się uda, od razu instaluje i restartuje dekoder. Hasło root i tak trzeba podać dwa razy, bo to dwa osobne połączenia z dekoderem.

Jeśli wolisz wszystko zrobić ręcznie, idź krokami poniżej.


### 1. Zainstaluj wtyczkę EPGImport

Na dekoderze z OpenATV wejdź w:

**Menu → Wtyczki → zielony przycisk „Zainstaluj wtyczki” → extensions**

Wyszukaj i zainstaluj pakiet o nazwie dokładnie **`epgimport`**. Nie instaluj pakietów `epgimport-sources` ani `epgimport-sources-dev` zamiast niego — to nie jest sama wtyczka.

Po instalacji pakiet zostaje na liście dodatków z zielonym znaczkiem. Można go też sprawdzić na liście pod czerwonym przyciskiem **„Usuń wtyczki”** — jeśli `epgimport` jest tam na zielono, wtyczka jest zainstalowana. Nic tam nie usuwaj.

EPGImport nie musi pokazywać się jako kafelek w **Menu → Wtyczki**. W jego ustawieniach opcja **„Pokaż 'EPGImport' we wtyczkach”** może być ustawiona na OFF. Ustawienia znajdziesz w:

**Menu → Ustawienia → EPG → Ustawienia importu EPG**

Jeśli tego ekranu nie ma, zrób restart GUI i sprawdź jeszcze raz.

### 2. Skopiuj pliki listy kanałów na dekoder

Pobierz z katalogu [`source/polishdvbt2epgplus/`](../source/polishdvbt2epgplus/) dwa pliki:

- `polishdvbt2epgplus.sources.xml` — mówi EPGImport, skąd pobrać EPG+,
- `polishdvbt2epgplus.channels.xml` — łączy kanały z EPG+ z kanałami w dekoderze.

Skopiuj oba pliki, bez zmiany nazw, do folderu:

```text
/etc/epgimport/
```

Najprościej zrobić to z komputera przez Sambę, przeciągając pliki na udział sieciowy dekodera, tak jak kopiuje się pliki na dysk sieciowy: otwórz w Eksploratorze `\\<adres-IP-dekodera>\Root\etc\epgimport\` i skopiuj tam oba pliki. Jeśli folderu `epgimport` nie ma w `/etc/`, utwórz go.

### 3. Zrestartuj GUI

Po skopiowaniu plików zrób restart GUI (wyglądu dekodera) albo restart całego dekodera. Bez tego nowe źródło może nie pojawić się na liście.

## Konfiguracja

1. Wejdź w **Menu → Ustawienia → EPG → Ustawienia importu EPG**.
2. Naciśnij **niebieski przycisk „Źródła”**.
3. Na liście **„Źródła importu EPG”** rozwiń kategorię **epg.ovh** i zaznacz **„EPG+ z epg.ovh”**.
4. Zapisz wybór **zielonym przyciskiem „Zapisz”**.
5. Uruchom pierwszy import ręcznie żółtym przyciskiem importu bieżącego źródła, jeśli jest widoczny na ekranie źródeł, albo opcją ręcznego importu w ustawieniach EPGImport.
6. Po zakończeniu importu sprawdź program na kilku kanałach, np. TV4, Polsat i Eska TV, także na następne dni.

Nie zaznaczaj dodatkowo źródeł Rytec ani `[azman] Poland XMLTV`, jeśli chcesz korzystać tylko z EPG+ z epg.ovh. Kilka źródeł dla tych samych kanałów utrudnia ustalenie, skąd pochodzi program.

### Zalecane ustawienia

W **Ustawieniach importu EPG** ustaw:

- **Automatyczny import EPG:** ON, o godzinie, gdy dekoder jest zwykle włączony albo w zwykłym trybie czuwania, np. rano.
- **Załaduj EPG tylko dla kanałów IPTV:** OFF — lista dotyczy kanałów naziemnych DVB-T2, nie IPTV.
- **Usuń bieżący EPG przed importem:** OFF, przynajmniej przy pierwszym imporcie, żeby nieudane pobranie nie kasowało dotychczasowego programu.
- **Załaduj długie opisy do X dni:** 5.
- **Pokaż 'EPGImport' we wtyczkach:** ON tylko, jeśli chcesz mieć kafelek wtyczki w menu Wtyczki; nie wpływa to na import.

Po zmianie ustawień zapisz je zielonym przyciskiem, jeśli ekran go pokazuje.

## Opcjonalnie: logo kanałów (picony)

Do tych samych kanałów można dołożyć logo (picony), też z serwisu epg.ovh: paczka [`logo.zip`](https://epg.ovh/logo.zip) zawiera ponad 500 logotypów nazwanych nazwą kanału, ze znakiem `+` zamiast spacji, np. `TV+4.png`.

Dekoder szuka picon w folderze o nazwie dokładnie `picon`. Są dwa miejsca do wyboru:

- **W pamięci dekodera**, w `/usr/share/enigma2/picon` — pendrive nie jest potrzebny. Minus: picony znikną po wgraniu nowego systemu (Flash Online) i są osobne dla każdego slotu MultiBoot, więc zachowaj logo na komputerze, żeby wgrać je ponownie.
- **Na pendrive** podpiętym do dekodera, w `/media/hdd/picon` — pendrive musi zostać podpięty, bo dekoder czyta logo prosto z niego; po wyjęciu ikony znikną, choć kanały i EPG będą działać dalej. Plus: picony przetrwają wgranie nowego systemu i działają w każdym slocie MultiBoot.

Wybierz jedno z tych miejsc. W systemie powinien być tylko jeden folder `picon`, inaczej dekoder może czytać logo ze starego miejsca.

Nazwa pliku picony to nazwa kanału małymi literami, tylko litery i cyfry, bez spacji i znaków specjalnych, np.:

- TV4 → `tv4.png`
- Eska TV → `eskatv.png`
- ANTENA HD → `antenahd.png`
- TVP3 Szczecin → `tvp3szczecin.png`

Czyli: pobierz `logo.zip`, wybierz logo kanałów z listy, zmień ich nazwy według powyższej zasady, włóż do folderu `picon` i skopiuj cały folder z komputera przez Sambę, zależnie od wybranego miejsca, do `\\<adres-IP-dekodera>\Root\usr\share\enigma2\` albo do `\\<adres-IP-dekodera>\Root\media\hdd\`. Potem zrestartuj dekoder i sprawdź logo na kilku kanałach, np. TV4, Polsat i Eska TV. Logotypy w paczce mają różne rozmiary — skórka dekodera sama je skaluje.

Jeśli po restarcie logo się nie pokazują, sprawdź, czy drugi folder `picon` nie został w tym drugim miejscu (`/usr/share/enigma2/` albo `/media/hdd/`) — zmień jego nazwę np. na `picon-stary` i zrestartuj dekoder jeszcze raz.

## Co znika po wgraniu nowego systemu (Flash Online)

Flash Online to wgranie całego nowego systemu w danym slocie, więc kasuje wszystko, co siedzi w pamięci tego slotu: wtyczkę EPGImport, oba pliki XML w `/etc/epgimport/`, ustawienie źródła EPG+ i picony trzymane w pamięci dekodera (`/usr/share/enigma2/picon`). Zostanie tylko podstawowy program nadawany razem z kanałami. Picony na pendrive (`/media/hdd/picon`) przetrwają, bo nie są częścią systemu.

Odbudowa jest prosta: zainstaluj `epgimport`, skopiuj oba pliki XML, zaznacz źródło „EPG+ z epg.ovh” i uruchom import — świeży program pobierze się sam z internetu. Picony w pamięci dekodera trzeba natomiast skopiować jeszcze raz z komputera, bo to pliki graficzne, których dekoder sam nie pobierze. Zachowaj więc paczkę z logo na komputerze.

Na co dzień EPG nie znika: restart dekodera ani zwykła aktualizacja pakietów go nie kasują, a automatyczny import sam odświeża program. Jeśli przy Flash Online przywrócisz kopię ustawień, część rzeczy wróci sama, ale pliki XML i picony i tak sprawdź potem i ewentualnie dokopiuj.

## Jak usunąć

Lista kanałów to tylko pliki, więc usuwa się ją ręcznie:

1. W EPGImport odznacz źródło „EPG+ z epg.ovh”, żeby dekoder przestał pobierać program z tej listy.
2. Przez Sambę z komputera (udział **Root**, folder `etc/epgimport`) usuń pliki `polishdvbt2epgplus.sources.xml` i `polishdvbt2epgplus.channels.xml`.
3. Jeśli nie chcesz piconów, usuń folder `picon` z `/usr/share/enigma2/` (albo z `/media/hdd/`, jeśli trzymasz je na pendrive).
4. Zrestartuj GUI. Samą wtyczkę EPGImport możesz zostawić — bez zaznaczonego źródła nic nie pobiera. Jeśli chcesz ją też usunąć, zrób to w menedżerze oprogramowania dekodera.

## Gdy coś nie działa

- **Nie ma kategorii epg.ovh na liście źródeł:** sprawdź, czy oba pliki XML są w `/etc/epgimport/`, mają dokładnie podane wyżej nazwy i czy po skopiowaniu był restart GUI.
- **EPGImport nie ma kafelka we Wtyczkach:** sprawdź ustawienie **„Pokaż 'EPGImport' we wtyczkach”** oraz listę pod czerwonym przyciskiem **„Usuń wtyczki”**. Brak kafelka nie oznacza braku wtyczki.
- **Import kończy się zerową liczbą wydarzeń:** sprawdź połączenie dekodera z internetem, datę i godzinę dekodera oraz czy źródło **„EPG+ z epg.ovh”** jest zaznaczone i zapisane.
- **Program jest na większości kanałów, ale brakuje go na jednym:** ten kanał może mieć inną referencję usługi w Twojej liście albo nie być wpisany w `polishdvbt2epgplus.channels.xml`. Dotyczy to zwłaszcza regionalnego TVP3 — na liście jest TVP3 Szczecin.
- **Nie ma logo kanałów:** sprawdź, czy folder nazywa się dokładnie `picon`, leży w wybranym miejscu (`/usr/share/enigma2/picon` albo `/media/hdd/picon`), pliki mają nazwy małymi literami bez spacji i czy po skopiowaniu był restart dekodera. Upewnij się też, że drugi folder `picon` nie został w tym drugim miejscu.
- **Oceny lub kategorie się nie pokazują:** EPG+ je zawiera, ale ich wyświetlanie zależy od skórki i ekranu EPG w dekoderze.

## Dane techniczne

- To lista kanałów dla EPGImport, nie wtyczka; instalator `polishdvbt2epgplus_1.0_all.ipk` zawiera pliki XML i picony.
- 41 darmowych, niekodowanych kanałów polskiej telewizji naziemnej DVB-T2.
- Dane programu (z kategoriami i ocenami) pobiera EPGImport z epg.ovh; sama lista nie działa w tle.

## Słowa kluczowe / Keywords

EPG, program telewizyjny, przewodnik programów, EPGImport, epg.ovh, EPG+, lista kanałów DVB-T2, telewizja naziemna Polska, multipleks MUX-1 MUX-2 MUX-3 MUX-6 MUX-8, kanały FTA, darmowe kanały, picony, logo kanałów, oceny filmów w EPG, kategorie programów, Enigma2, OpenATV, Octagon SF8008, Polish terrestrial TV guide, channel list, free-to-air channels, picons, channel logos.

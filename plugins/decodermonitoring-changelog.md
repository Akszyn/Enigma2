# DecoderMonitoring — dziennik zmian

## 3.0 — 2027-01-01

- Ping do routera jest teraz prawdziwym pingiem ICMP i jest domyślnie włączony. Wcześniejsza próba połączenia TCP nie dawała wyniku na routerach z zamkniętymi portami 53/80 i encja Ping znikała z Home Assistant.
- Zahartowane raportowanie obciążenia procesora, adresu IP, prędkości łącza LAN i pingu: pojedynczy błąd odczytu nie przerywa już całego cyklu pomiarów.
- Autowykrywanie dekodera w sieci (zeroconf) przy dodawaniu integracji Enigma2 Monitor & Control w Home Assistant; dane podzespołów nadal pod adresem `http://<adres-IP-dekodera>:8088/status.json`.
- Naprawiono ogłaszanie usługi autowykrywania (Avahi): błąd przy ogłaszaniu nie może już zatrzymać programu ani serwera statusu — wcześniej mógł uniemożliwić start programu i wszystkie encje były niedostępne.
- Ekran ustawień (GUI), analiza multipleksów DVB-T2 i przegląd MUX w czuwaniu działają jak w wersji 2.3.

## 2.3 — 2027-01-01

- Analiza multipleksów DVB-T2: osobne encje SNR i BER dla każdego MUX-a w Home Assistant (np. MUX-2 SNR), aktualizowane, gdy dany MUX gra, plus encja Aktualny MUX. Multipleksy rozpoznawane z listy kanałów dekodera (lamedb).
- Przegląd multipleksów w czuwaniu: co godzinę przez całą dobę dekoder sam przełącza się na chwilę na każdy MUX i mierzy sygnał, potem wraca na poprzedni kanał. Wyświetlacz i LED zostają zgaszone. Przegląd przerywa się od razu po wybudzeniu dekodera i nie startuje podczas nagrywania ani zdalnego oglądania (stream). Godziny i interwał ustawisz w GUI wtyczki.
- Endpoint statusu HTTP dla integracji Home Assistant (HACS): podzespoły dekodera pod adresem `http://<adres-IP-dekodera>:8088/status.json`, przełącznik w ustawieniach wtyczki. Podział torów: podzespoły przez HACS, sygnał anteny/MUX i TV przez MQTT — encje w Home Assistant się nie dublują, a w GUI każda kategoria i czujnik ma oznaczony tor [HACS] albo [MQTT].
- Poprawiono ekran „co nowego”: pojawia się ok. 15 s po starcie interfejsu, da się go zamknąć pilotem (OK, zielony, czerwony, wyjście), a wersja zapisuje się dopiero po zamknięciu. Wcześniej wersja zapisywała się przed wyświetleniem, więc ekran mógł się w ogóle nie pokazać.

## 2.0 — 2026-12-31

- Dodano ekran ustawień (GUI) na liście wtyczek, z własną ikoną: włączone/wyłączone, host brokera MQTT, port, użytkownik, hasło (maskowane), Client ID i interwał wysyłki. Ustawienia zapisują się do pliku `/etc/decodermonitoring.conf`, a program odczytuje go w każdym cyklu, więc zmiany z GUI albo z edycji pliku działają bez restartu usługi.
- Przełączniki kategorii (System, DVB-T2, Dyski, Aktualizacje, Sieć, TV i nagrywanie) i poszczególnych czujników: wybierasz, co trafia do Home Assistant. Wyłączenie kategorii wyłącza wszystkie jej czujniki, a wyłączone encje znikają z Home Assistant.
- Dodatkowe czujniki, domyślnie wyłączone: czuwanie, aktualny kanał, aktualny program, głośność, wyciszenie, nagrywanie, odbiór i wysyłka sieci, sygnał WiFi, adres IP, częstotliwość tunera, timery nagrywania, nagrania na dysku, liczba procesów, prędkość łącza LAN i ping do routera.
- `expire_after` wydłużony ze 180 do 300 sekund, żeby encje w Home Assistant nie migały jako niedostępne przy pojedynczym potknięciu wysyłki.
- Ekran „co nowego” pokazuje się raz, przy pierwszym uruchomieniu po aktualizacji.

## 1.2 — 2026-12-28

- Poprawiono skrypt startowy usługi. Wcześniejsza wersja blokowała restart i wyłączanie dekodera, bo przy zatrzymywaniu usługi wchodziła w pętlę.

## 1.1 — 2026-12-27

- Dodano czujnik „Aktualizacja Enigmy” i liczbę pakietów do aktualizacji. Feed jest sprawdzany co 6 godzin.

## 1.0 — 2026-12-27

- Pierwsza wersja w feedzie.
- Wysyłanie danych dekodera co 60 sekund przez MQTT do Home Assistant; po 180 sekundach bez danych encje stają się niedostępne.
- Czujniki: CPU, temperatura CPU, częstotliwość CPU, RAM, swap, dysk, pendrive `/media/usb`, load 1/5/15 minut, jakość sygnału tunera (SNR, AGC, BER), lock tunera, wersja OpenATV, numer slotu i czas pracy.
- Podział encji Home Assistant na sekcje Sensory i Diagnostyka.
- Nazwa, model i producent urządzenia odczytywane z informacji o dekoderze.
- Instalator tworzy plik konfiguracyjny `/etc/decodermonitoring.conf` tylko przy pierwszej instalacji, z prawami 600, i nie nadpisuje go przy aktualizacji.

# DecoderMonitoring — dziennik zmian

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

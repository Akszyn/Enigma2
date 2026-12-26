# NightDarkStandby — pliki

Dodatek nocą wyłącza wyświetlacz i diodę dekodera w trybie czuwania. Pełny opis: [`plugins/nightdarkstandby.md`](../../plugins/nightdarkstandby.md).

| Plik | Do czego służy |
|---|---|
| `plugin.py` | Sam dodatek. Kopiuje się go na dekoder do folderu `/usr/lib/enigma2/python/Plugins/Extensions/NightDarkStandby/`. Na początku pliku są współrzędne miejsca (domyślnie Szczecin) do liczenia wschodu i zachodu słońca. |
| `plugin-test.py` | Wersja testowa z wymuszonym trybem nocnym niezależnie od pory dnia. Kopiuje się ją jako `plugin.py`, żeby sprawdzić gaszenie wyświetlacza i diody w czuwaniu. |
| `__init__.py` | Pusty plik wymagany przez Enigma2, żeby zobaczyła wtyczkę. Kopiuje się go razem z `plugin.py`. |
| `install.sh` | Skrypt, który sam pobiera `plugin.py` z tego repozytorium i umieszcza go we właściwym folderze na dekoderze. Uruchamia się go na dekoderze przez SSH. |

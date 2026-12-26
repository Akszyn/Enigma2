# NighttimeDisplay — pliki

Dodatek nocą wyłącza wyświetlacz i diodę dekodera w trybie czuwania. Pełny opis: [`plugins/nighttime-display.md`](../../plugins/nighttime-display.md).

| Plik | Do czego służy |
|---|---|
| `plugin.py` | Sam dodatek. Kopiuje się go na dekoder do folderu `/usr/lib/enigma2/python/Plugins/Extensions/NighttimeDisplay/`. Na początku pliku są współrzędne miejsca (domyślnie Szczecin) do liczenia wschodu i zachodu słońca. |
| `install.sh` | Skrypt, który sam pobiera `plugin.py` z tego repozytorium i umieszcza go we właściwym folderze na dekoderze. Uruchamia się go na dekoderze przez SSH. |

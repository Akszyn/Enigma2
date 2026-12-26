# NighttimeDisplay

Własna wtyczka Enigma2, która nocą całkowicie gasi wyświetlacz przedni i diodę LED dekodera w trybie standby — nic nie świeci w sypialni. Po włączeniu dekodera jasność jest normalna, a rano ustawienia wracają automatycznie.

## Co robi

- Okno nocne liczy lokalnie z zachodu i wschodu słońca (bez internetu), przycięte do przedziału 17:00–7:00.
- Działa tylko w normalnym standby; włączony dekoder zawsze ma normalną jasność.
- Przywraca jasność i kolory LED z ustawień OpenATV po zakończeniu nocy albo po wybudzeniu.

## Instalacja

Pakiet: [`pakiety/enigma2-plugin-extensions-nighttimedisplay_1.2_all.ipk`](../pakiety/enigma2-plugin-extensions-nighttimedisplay_1.2_all.ipk)

1. Pobierz `.ipk` na telefon/komputer.
2. W OpenWebif otwórz Packages i wgraj pakiet (wymaga „Allow IPK Upload").
3. Zrestartuj GUI dekodera.

Testowane na Octagon SF8008 / OpenATV. Współrzędne do obliczeń słońca są ustawione dla Szczecina — dla innej lokalizacji trzeba je zmienić w kodzie wtyczki.

## Odinstalowanie

Usuń katalog `/usr/lib/enigma2/python/Plugins/Extensions/NighttimeDisplay` i zrestartuj GUI.

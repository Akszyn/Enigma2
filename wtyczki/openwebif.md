# OpenWebif

Interfejs WWW dekodera Enigma2 działający w przeglądarce.

## Co robi

- Lista kanałów, EPG, przełączanie kanałów i streaming do komputera/telefonu.
- Timery, nagrania, zrzut ekranu z dekodera, zdalny pilot.
- Terminal, menedżer pakietów i instalacja pakietów `.ipk` z przeglądarki (Packages; wymaga włączonego „Allow IPK Upload" w ustawieniach wtyczki).
- API używane przez aplikacje mobilne, np. dreamDroid i Sonasat.

## Instalacja

Zwykle preinstalowana w OpenATV. Jeśli jej nie ma: feed OpenATV, pakiet `enigma2-plugin-extensions-openwebif`. Po instalacji restart GUI i wejście na adres IP dekodera w przeglądarce.

## Uwagi

- Włącz logowanie i HTTPS, zwłaszcza przy dostępie spoza sieci domowej.
- Nie przekierowuj portów 80/443/8001 na routerze; do zdalnego dostępu użyj VPN, np. Tailscale.
- Niektóre aplikacje nie akceptują samopodpisanego certyfikatu HTTPS — w sieci VPN można wtedy użyć HTTP.

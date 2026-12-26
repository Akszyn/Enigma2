# LCD4linux

Rozbudowana wtyczka do graficznych wyświetlaczy LCD dekoderów Enigma2: własne ekrany z zegarem, EPG, pogodą, okładkami i wykresami, także nocna jasność wyświetlacza.

## Co robi

- Projektowanie ekranów LCD z wielu elementów (tekst, grafika, paski postępu).
- Osobna jasność dzienna i nocna dla wyświetlacza.

## Instalacja

Feed OpenATV: pakiet `enigma2-plugin-extensions-lcd4linux`.

## Uwagi

- To ciężka wtyczka nastawiona na graficzne LCD; na dekoderach z prostym wyświetlaczem segmentowym i osobną diodą LED (np. Octagon SF8008) może nie kontrolować LED.
- Jeśli chodzi tylko o gaszenie wyświetlacza i LED nocą w standby, lżejszą alternatywą jest [NighttimeDisplay](nighttime-display.md).

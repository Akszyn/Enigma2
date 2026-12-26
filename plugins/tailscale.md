# Tailscale — dostęp do dekodera poza domem

## Co to robi

Tailscale łączy dekoder z Twoim telefonem i komputerem w jedną prywatną, bezpieczną sieć. Dzięki temu poza domem możesz otworzyć stronę dekodera, zmienić kanał albo oglądać telewizję z dekodera na telefonie — bez otwierania dekodera na cały internet i bez przekierowywania portów na routerze.

## Jak włączyć

1. Zainstaluj z listy dodatków dekodera (feed OpenATV) dwa pakiety: `tailscale` i `tailscaled`.
2. Połącz się z dekoderem przez SSH (wiersz poleceń) i wpisz:

   ```
   update-rc.d tailscaled defaults
   /etc/init.d/tailscaled start
   tailscale up --hostname=dekoder --accept-dns=false --accept-routes=false
   ```

3. Dekoder pokaże link — otwórz go i potwierdź dodanie dekodera do swojego konta Tailscale.
4. W panelu Tailscale wyłącz wygasanie klucza dla dekodera, żeby połączenie nie przestało działać po kilku miesiącach.

## Uwagi

- Dekoder zostawiaj w zwykłym czuwaniu, nie w głębokim. W głębokim czuwaniu dekoder jest wyłączony i nie odpowie.
- **Aktualizuj tylko pakietami z listy dodatków OpenATV.** Nie używaj przycisku aktualizacji w panelu Tailscale — taka aktualizacja wcześniej psuła działanie na tym dekoderze.
- Wgranie całego nowego systemu dekodera (Flash Online) usuwa Tailscale i autostart — trzeba je wtedy włączyć od nowa.
- Nie otwieraj portów dekodera na routerze; dostęp zdalny ma iść wyłącznie przez Tailscale.

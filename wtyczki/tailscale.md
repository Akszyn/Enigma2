# Tailscale — dostęp do dekodera poza domem

## Co to robi

Tailscale łączy dekoder z Twoim telefonem i komputerem w jedną prywatną, bezpieczną sieć. Dzięki temu poza domem możesz otworzyć stronę dekodera, zmienić kanał albo oglądać telewizję z dekodera na telefonie — bez otwierania dekodera na cały internet.

## Jak włączyć

1. Zainstaluj z listy dodatków dekodera dwa pakiety: `tailscale` i `tailscaled`.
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
- Tailscale aktualizuj tylko z listy dodatków dekodera, nie z panelu Tailscale.
- Wgranie całego nowego systemu dekodera usuwa Tailscale — trzeba go wtedy włączyć od nowa.

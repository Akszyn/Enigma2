# Tailscale

Klient VPN Tailscale na dekoderze Enigma2 — bezpieczny zdalny dostęp do OpenWebif, SSH i streamingu z telefonu/komputera spoza domu, bez przekierowywania portów na routerze.

## Instalacja

1. Zainstaluj pakiety `tailscale` i `tailscaled` z feedu OpenATV.
2. Włącz autostart i uruchom usługę:

   ```
   update-rc.d tailscaled defaults
   /etc/init.d/tailscaled start
   ```

3. Dołącz dekoder do swojego tailnetu:

   ```
   tailscale up --hostname=dekoder --accept-dns=false --accept-routes=false
   ```

4. Potwierdź urządzenie w panelu Tailscale i wyłącz wygasanie klucza (key expiry), żeby dostęp nie przestał działać po czasie.

## Uwagi

- Dekoder musi zostawać w normalnym standby, nie deep standby — inaczej nie odpowie zdalnie.
- Aktualizuj Tailscale tylko pakietami OpenATV, nie z panelu Tailscale.
- Flash Online kasuje stan i autostart Tailscale — po nim instalacja i dołączanie od nowa.

# Tailscale

- **Status u Adriana:** działa na stabilnym Slot 2
- **Dekoder:** Octagon SF8008 V3 Supreme Combo, OpenATV (Slot 2 stabilny = główny, Slot 1 beta = testy)

## Do czego służy

Zdalny dostęp do dekodera (OpenWebif, SSH, streaming) przez tailnet, nazwa dekoder. Dekoder zostaje w normalnym standby, nie deep standby.

## Instalacja

Pakiety tailscale/tailscaled z feedu OpenATV; autostart update-rc.d, potem tailscale up --hostname=dekoder.

## Uwagi

Aktualizować TYLKO pakietami OpenATV, nigdy z panelu Tailscale (to już raz zepsuło usługę). Flash Online kasuje stan/autostart — po nim instalacja od nowa. Zwykła aktualizacja pakietów to nie Flash Online.

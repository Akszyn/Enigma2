# DecoderControl — pliki

Program pozwala sterować dekoderem z Home Assistant: przyciski restartu
GUI, restartu dekodera i przełączenia slotu oraz obraz bieżącego kanału
jako kamera. Pełny opis:
[`plugins/decodercontrol.md`](../../plugins/decodercontrol.md).

| Plik | Do czego służy |
|---|---|
| `decodercontrol.py` | Sam program. Kopiuje się go na dekoder jako `/usr/bin/decodercontrol` i pozwala uruchamiać. Słucha na porcie 8089: `GET /status.json` podaje sloty i bieżący kanał, a `POST /control` wykonuje akcje `restart_gui`, `reboot` i `switch_slot`. |
| `plugin.py` | Ekran ustawień (GUI) na liście wtyczek. Kopiuje się go na dekoder jako `/usr/lib/enigma2/python/Plugins/Extensions/DecoderControl/plugin.py`, razem z pustym `__init__.py` i ikoną `plugin.png` z pakietu. |
| `decodercontrol.init` | Skrypt startowy: kopiuje się go na dekoder jako `/etc/init.d/decodercontrol`, żeby program wstawał sam po restarcie dekodera. |
| `decodercontrol.conf.example` | Przykład ustawień: włączone/wyłączone, port HTTP i tryb obrazu do Home Assistant. Na dekoderze ma się nazywać `/etc/decodercontrol.conf`. |

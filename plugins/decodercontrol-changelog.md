# DecoderControl — dziennik zmian

## 1.1 — 2027-01-01

- Home Assistant widzi teraz wersję obrazu w każdym slocie (beta czy stabilny) przy wyborze slotu — także dla pozostałych slotów, nie tylko bieżącego.

## 1.0 — 2027-01-01

- Pierwsza wersja w feedzie.
- Sterowanie dekoderem z Home Assistant: przyciski restart GUI, restart dekodera i przełączenie slotu (z restartem na wybrany slot).
- Obraz bieżącego kanału jako kamera w Home Assistant, z wyborem trybu w ustawieniach: pełny strumień, transkodowany (płynniejszy, niższa jakość) albo tylko zdjęcia.
- Ekran ustawień (GUI) na liście wtyczek, z własną ikoną: włączone/wyłączone, port HTTP (domyślnie 8089) i tryb obrazu. Ustawienia zapisują się do pliku `/etc/decodercontrol.conf`, a usługa restartuje się sama po zapisie.
- Dekoder ogłasza się w sieci lokalnej przez Avahi (`_decodercontrol._tcp`), więc Home Assistant może go sam wykryć; błąd zapisu usługi Avahi nie zatrzymuje programu.
- Osobna wtyczka od DecoderMonitoring, który zajmuje się tylko monitoringiem — obie mogą działać razem.
- Instalator tworzy plik konfiguracyjny `/etc/decodercontrol.conf` tylko przy pierwszej instalacji, z prawami 600, i nie nadpisuje go przy aktualizacji; przy `enabled=false` usługa zostaje zatrzymana.
- Ekran „co nowego” pokazuje się raz, przy pierwszym uruchomieniu po aktualizacji.

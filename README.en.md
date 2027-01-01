# Enigma2 / OpenATV receiver plugins + Home Assistant integration

[Polish version](README.md)

[![Open repository in HACS](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=Akszyn&repository=Enigma2&category=integration)
[![Add integration](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=decodermonitoring)

Add-ons for an Enigma2 TV receiver (e.g. OpenATV), tested on an Octagon SF8008. Each description explains in plain words what the add-on does and how to install it. Detailed descriptions are in Polish; this page is the English overview.

## Add-ons

| Add-on | What it does |
|---|---|
| [DecoderMonitoring](plugins/decodermonitoring.md) | **Receiver monitoring in Home Assistant** — load, temperature, memory and disk via the HACS integration; antenna/MUX signal and TV state via MQTT; DVB-T2 multiplex analysis |
| DecoderControl | **Receiver control from Home Assistant** — restart GUI, reboot and slot-switch buttons; current channel as a camera. A separate plugin from monitoring |
| [NightDarkStandby](plugins/nightdarkstandby.md) | **Front display and standby LED off at night**, on a sunset-to-sunrise schedule clamped to 17:00–9:00 |
| [PolishDVBT2EPGPlus](plugins/polishdvbt2epgplus.md) | **Polish DVB-T2 channel list for EPG+** (epg.ovh) with picons, for the EPGImport plugin — not a plugin, just channel-list files |

## Home Assistant in one click

The **Enigma2 Monitor & Control** integration combines monitoring and control in a single Home Assistant device.

1. Add the repository to HACS: [![Open repository in HACS](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=Akszyn&repository=Enigma2&category=integration)
2. Download the integration and restart Home Assistant.
3. Add the integration with the receiver address: [![Add integration](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=decodermonitoring)

Ready-made automations (blueprints):

| Blueprint | What it does | Import |
|---|---|---|
| Antenna alert | Notification when tuner SNR drops below a threshold or BER stays above zero | [![Import](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fraw.githubusercontent.com%2FAkszyn%2FEnigma2%2Fmain%2Fblueprints%2Fautomation%2Fdecodermonitoring%2Fantenna_alert.yaml) |
| Update notification | Notification when an OpenATV/package update is waiting on the receiver | [![Import](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fraw.githubusercontent.com%2FAkszyn%2FEnigma2%2Fmain%2Fblueprints%2Fautomation%2Fdecodermonitoring%2Fupdate_notify.yaml) |

Integration details and the HACS/MQTT data split: [docs/hacs.md](docs/hacs.md).

## EPG channels covered

The PolishDVBT2EPGPlus channel list covers **41 free-to-air Polish terrestrial (DVB-T2) channels**: general channels (TVP1, TVP2, Polsat, TVN, TV4, TV Puls, TVN 7, PULS 2, TV6, Super Polsat, TTV, Antena HD, Stopklatka TV, Fokus TV, TV Trwam, Alfa TVP, TVP Polonia, Belsat TV), TVP thematic channels (Kultura, Historia, Sport, Info, ABC, ABC 2, Kobieta, Dokument, Rozrywka, Nauka, World, Historia 2, Kultura 2), music channels (Eska TV, Polo TV), news channels (Nowa TV, WP, Newsmax Polska, Republika, wPolsce24, Wydarzenia 24, Polsat News Polityka — the free-to-air MUX-4 channel) and the regional TVP3 Szczecin (replace it with your own regional TVP3 elsewhere). The guide comes from epg.ovh EPG+ (`pltv.gz`). The list deliberately covers free-to-air channels only.

## Installing on the receiver

The easiest way is the dedicated opkg feed — after adding it, the plugins appear in the OpenATV plugin installation menu and updates arrive with system updates. Instructions: [feed/README.md](feed/README.md).

Ready-to-install `.ipk` packages are in [`packages/`](packages/), source files for manual installation in [`source/`](source/).

## Good to know

- Test a new add-on on a separate receiver system first if your receiver supports MultiBoot.
- Flashing a whole new receiver image removes add-ons and their settings. A normal package update does not.
- Never put passwords in files on the internet. A password belongs only on the receiver.

## License

[MIT](LICENSE) — you may use and modify these add-ons freely, without warranty.

## Keywords

Enigma2, OpenATV, OpenPLi, OpenViX, receiver, set-top box, STB, tuner, plugin, add-on, extension, Octagon SF8008, SF8008 Supreme, front display dimming, display off at night, standby LED off, night mode, dark standby, sunset, sunrise, display brightness, front panel, VFD, OLED, EPG, TV guide, programme guide, EPGImport, epg.ovh, EPG+, channel list, DVB-T2, terrestrial TV, multiplex, MUX, picons, channel logos, Home Assistant, HACS, Home Assistant integration, MQTT, Mosquitto, receiver monitoring, receiver control, CPU temperature, CPU load, RAM usage, disk usage, Grafana, InfluxDB, ipk package, plugin installation, Samba, OpenWebif.

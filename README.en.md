# Enigma2 / OpenATV receiver plugins — display dimming at night, DVB-T2 EPG, receiver monitoring

Enigma2 plugins: front display and standby LED off at night (NightDarkStandby, display dimmer, brightness schedule from sunset to sunrise, clamped to 17:00-9:00), Polish DVB-T2 channel list for EPG+ with picons (PolishDVBT2EPGPlus) and receiver CPU temperature and load monitoring in Home Assistant via MQTT and HACS (DecoderMonitoring). Plain-language descriptions of add-ons for an Enigma2 TV receiver (e.g. OpenATV), tested on an Octagon SF8008. Each description explains in simple words what the add-on does and how to install it yourself. Detailed descriptions are in Polish; this page is the English overview.

| Add-on | What it does |
|---|---|
| [PolishDVBT2EPGPlus](plugins/polishdvbt2epgplus.md) | Polish DVB-T2 channel list for the EPG+ guide (epg.ovh), for the EPGImport plugin — not a plugin, just channel-list files |
| [NightDarkStandby](plugins/nightdarkstandby.md) | Turns the front display and LED fully off at night in standby; normal brightness when the receiver is on. Based on the NighttimeDisplay plugin by Deseteral, rewritten and simplified. Prepared for Szczecin; for another city change `LAT, LON` at the top of `plugin.py` |
| [DecoderMonitoring](plugins/decodermonitoring.md) | Receiver load, temperature, memory and disk usage in Home Assistant — hardware via [HACS](docs/hacs.md), antenna/MUX signal and TV state via MQTT. Written from scratch, inspired by the Home Assistant system monitor |

Files for manual installation are in [`source/`](source/), ready-to-install packages in [`packages/`](packages/).

## EPG channels covered

The included PolishDVBT2EPGPlus channel list covers **41 free-to-air Polish terrestrial (DVB-T2) channels**: general channels (TVP1, TVP2, Polsat, TVN, TV4, TV Puls, TVN 7, PULS 2, TV6, Super Polsat, TTV, Antena HD, Stopklatka TV, Fokus TV, TV Trwam, Alfa TVP, TVP Polonia, Belsat TV), TVP thematic channels (Kultura, Historia, Sport, Info, ABC, ABC 2, Kobieta, Dokument, Rozrywka, Nauka, World, Historia 2, Kultura 2), music channels (Eska TV, Polo TV), news channels (Nowa TV, WP, Newsmax Polska, Republika, wPolsce24, Wydarzenia 24, Polsat News Polityka — the free-to-air MUX-4 channel) and the regional TVP3 Szczecin (replace it with your own regional TVP3 elsewhere). The guide comes from epg.ovh EPG+ (`pltv.gz`). The list deliberately covers free-to-air channels only. The encrypted MUX-4 channels (Polsat Box "Sport i Informacje": Polsat Sport 1/2, Eurosport 1/2, Eleven Sports 1/2, TVN Turbo, TVN Style, Polsat News, TVN24) have EPG+ data but are not included, as they cannot be watched without a subscription. Test channels and HbbTV services have no EPG+ equivalent, so they are not on the list.

## Good to know

- Test a new add-on on a separate receiver system first if your receiver supports MultiBoot.
- Flashing a whole new receiver image removes add-ons and their settings. A normal package update does not.
- Never put passwords in files on the internet. A password belongs only on the receiver.

## Home Assistant via HACS

DecoderMonitoring is also a Home Assistant integration installable
through HACS: HACS → Custom repositories → add
`https://github.com/Akszyn/Enigma2` (category Integration) → download
DecoderMonitoring → restart Home Assistant → add the integration with
the receiver address. Details and the HACS/MQTT data split:
[docs/hacs.md](docs/hacs.md).

## License

[MIT](LICENSE) — you may use and modify these add-ons freely, without warranty.

## Install from the feed

All packages can also be installed from a dedicated opkg feed — after adding it, the plugins appear in the OpenATV plugin installation menu and updates arrive with system updates. Instructions: [feed/README.md](feed/README.md).

## Keywords

Enigma2, OpenATV, OpenPLi, OpenViX, receiver, set-top box, STB, tuner, plugin, add-on, extension, Octagon SF8008, SF8008 Supreme, front display dimming, display off at night, standby LED off, night mode, dark standby, sunset, sunrise, display brightness, front panel, VFD, OLED, EPG, TV guide, programme guide, EPGImport, epg.ovh, EPG+, channel list, DVB-T2, terrestrial TV, multiplex, MUX, picons, channel logos, Home Assistant, HACS, Home Assistant integration, MQTT, Mosquitto, receiver monitoring, CPU temperature, CPU load, RAM usage, disk usage, Grafana, InfluxDB, ipk package, plugin installation, Samba, OpenWebif.

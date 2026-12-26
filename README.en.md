# Enigma2 receiver plugins

Plain-language descriptions of add-ons for an Enigma2 TV receiver (e.g. OpenATV), tested on an Octagon SF8008. Each description explains in simple words what the add-on does and how to install it yourself. Detailed descriptions are in Polish; this page is the English overview.

| Add-on | What it does |
|---|---|
| [EPGImport](plugins/epgimport.md) | Downloads the TV guide from the internet so the receiver shows what is on now and later (Polish EPG+ source included) |
| [Tailscale](plugins/tailscale.md) | Secure access to the receiver from your phone outside home, without opening ports on the router |
| [NighttimeDisplay](plugins/nighttime-display.md) | Turns the front display and LED fully off at night in standby; normal brightness when the receiver is on |
| [dekoder-monitor](plugins/dekoder-monitor.md) | Sends receiver load, temperature, memory and disk usage to Home Assistant via MQTT |
| [MyMetrixLite](plugins/mymetrixlite.md) | Changes the look of the receiver menu: colours, text size and on-screen layout |

Files for manual installation are in [`source/`](source/), ready-to-install packages in [`packages/`](packages/).

## EPG channels covered

The included EPGImport source covers **51 Polish terrestrial (DVB-T2) channels**: general channels (TVP1, TVP2, Polsat, TVN, TV4, TV Puls, TVN 7, PULS 2, TV6, Super Polsat, TTV, Antena HD, Stopklatka TV, Fokus TV, TV Trwam, Alfa TVP, TVP Polonia, Belsat TV), TVP thematic channels (Kultura, Historia, Sport, Info, ABC, ABC 2, Kobieta, Dokument, Rozrywka, Nauka, World, Historia 2, Kultura 2), music channels (Eska TV, Polo TV), news channels (Nowa TV, WP, Newsmax Polska, Republika, wPolsce24, Wydarzenia 24, Polsat News HD, Polsat News Polityka, TVN24 HD), sports and other pay channels (Polsat Sport 1/2, Eurosport 1/2, Eleven Sports 1/2, TVN Turbo HD, TVN Style) and the regional TVP3 Szczecin (replace it with your own regional TVP3 elsewhere). The guide comes from epg.ovh EPG+ (`pltv.gz`). The encrypted MUX-4 channels (Polsat Box "Sport i Informacje": Polsat Sport 1/2, Eurosport 1/2, Eleven Sports 1/2, TVN Turbo, TVN Style, Polsat News, TVN24) all have EPG+ data and are on the list, but the mappings point to their satellite counterparts, not their terrestrial MUX-4 entries; attaching the guide to the terrestrial entries requires their terrestrial service references from a scan that includes encrypted channels. Test channels and HbbTV services have no EPG+ equivalent, so they are not on the list.

## Good to know

- Test a new add-on on a separate receiver system first if your receiver supports MultiBoot.
- Flashing a whole new receiver image removes add-ons and their settings. A normal package update does not.
- Never put passwords in files on the internet. A password belongs only on the receiver.
- Update Tailscale only from the OpenATV add-on feed, not from the update button in the Tailscale panel.

## License

[MIT](LICENSE) — you may use and modify these add-ons freely, without warranty.

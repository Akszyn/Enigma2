# DecoderMonitoring - GUI ustawień MQTT; ustawienia zapisują się do pliku conf.
from Plugins.Plugin import PluginDescriptor
from Components.config import (config, configfile, ConfigSubsection, ConfigYesNo,
                               ConfigInteger, ConfigText, ConfigPassword, getConfigListEntry)
from Components.ConfigList import ConfigListScreen
from Components.ActionMap import ActionMap
from Components.Sources.StaticText import StaticText
from Components.ScrollLabel import ScrollLabel
from Screens.Screen import Screen
import os
import subprocess

CONF = "/etc/decodermonitoring.conf"
CATEGORY_TOGGLES = [('cat_system', 'Kategoria: System'), ('cat_dvbt2', 'Kategoria: DVB-T2'), ('cat_disks', 'Kategoria: Dyski'), ('cat_updates', 'Kategoria: Aktualizacje'), ('cat_network', 'Kategoria: Sieć'), ('cat_tv', 'Kategoria: TV i nagrywanie')]
SENSOR_TOGGLES = [('cpu_percent', 'CPU'), ('cpu_temp_c', 'Temperatura CPU'), ('cpu_freq_mhz', 'Częstotliwość CPU'), ('ram_used_percent', 'RAM'), ('ram_available_mb', 'RAM wolny'), ('swap_used_percent', 'Swap %'), ('swap_used_mb', 'Swap użyty'), ('swap_total_mb', 'Swap rozmiar'), ('load1', 'Load 1m'), ('load5', 'Load 5m'), ('load15', 'Load 15m'), ('disk_root_used_percent', 'Dysk root'), ('disk_hdd_free_gb', 'Wolne /media/hdd'), ('usb_used_percent', 'Pendrive %'), ('usb_total_gb', 'Pendrive rozmiar'), ('usb_free_gb', 'Pendrive wolne'), ('tuner_snr_percent', 'Tuner SNR %'), ('tuner_snr_db', 'Tuner SNR dB'), ('tuner_agc_percent', 'Tuner AGC'), ('tuner_ber', 'Tuner BER'), ('tuner_lock', 'Tuner lock'), ('openatv_version', 'Wersja OpenATV'), ('image_slot', 'Slot obrazu'), ('uptime_h', 'Uptime'), ('updates_available', 'Aktualizacja Enigmy'), ('updates_count', 'Pakiety do aktualizacji'), ('standby', 'Czuwanie'), ('current_channel', 'Aktualny kanał'), ('current_program', 'Aktualny program'), ('volume', 'Głośność'), ('muted', 'Wyciszenie'), ('recording', 'Nagrywanie'), ('network_rx_kbps', 'Sieć odbiór'), ('network_tx_kbps', 'Sieć wysyłka'), ('wifi_signal_dbm', 'Sygnał WiFi'), ('ip_address', 'Adres IP'), ('tuner_frequency_mhz', 'Częstotliwość tunera'), ('timers_count', 'Timery nagrywania'), ('recordings_count', 'Nagrania na dysku'), ('process_count', 'Liczba procesów'), ('link_speed_mbps', 'Prędkość łącza LAN'), ('gateway_ping_ms', 'Ping do routera')]
DEFAULT_ON = {key for key, label in SENSOR_TOGGLES} - {'network_tx_kbps', 'ip_address', 'current_channel', 'current_program', 'volume', 'timers_count', 'recording', 'wifi_signal_dbm', 'muted', 'network_rx_kbps', 'tuner_frequency_mhz', 'standby', 'process_count', 'recordings_count', 'link_speed_mbps', 'gateway_ping_ms'}
VERSION = "2.0"
CHANGELOG = """DecoderMonitoring 2.0

- Dodano ekran ustawień (GUI) w menu wtyczek: włączone/wyłączone, host brokera MQTT, port, użytkownik, hasło (maskowane), client_id i interwał wysyłki. Ustawienia zapisują się do pliku /etc/decodermonitoring.conf i działają bez restartu usługi.
- Przełączniki kategorii i poszczególnych czujników: wybierasz, co trafia do Home Assistant. Dodatkowe czujniki (m.in. aktualny kanał i program, głośność, sieć, WiFi, ping do routera) są domyślnie wyłączone.
- Wtyczka wyświetla się na liście wtyczek i ma własną ikonę.
- expire_after wydłużony ze 180 do 300 s, żeby encje w Home Assistant nie migały jako niedostępne przy pojedynczym potknięciu wysyłki.
- Ten ekran pokazuje się raz, przy pierwszym uruchomieniu po aktualizacji.

1.2
- Poprawiono skrypt startowy: wcześniej plik /etc/init.d/decodermonitoring był samym programem, więc zamykanie systemu wywoływało go z parametrem stop i wchodziło w pętlę, blokując restart i wyłączanie z menu.

1.1
- Dodano sensory aktualizacji Enigmy: dostępność i liczbę pakietów, sprawdzane co 6 godzin.

1.0
- Pierwsza wersja w feedzie: CPU, temperatura, RAM, dysk, sygnał tunera DVB-T2 i inne dane wysyłane co 60 s przez MQTT do Home Assistant.
"""

config.plugins.decodermonitoring = ConfigSubsection()
config.plugins.decodermonitoring.last_seen_version = ConfigText(default="", fixed_size=False)


def _read_conf():
    cfg = {"host": "192.168.1.10", "port": "1883", "username": "",
           "password": "", "client_id": "decodermonitoring", "interval": "60",
           "enabled": "true", "send_system": "true", "send_tuner": "true", "send_disks": "true", "send_updates": "true"}
    try:
        with open(CONF) as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#") and "=" in line:
                    k, v = line.split("=", 1)
                    cfg[k.strip()] = v.strip()
    except OSError:
        pass
    return cfg


def _write_conf(cfg):
    known = ("host", "port", "username", "password", "client_id",
             "interval", "enabled", "send_system", "send_tuner", "send_disks", "send_updates")
    lines = []
    for key in known:
        lines.append("%s=%s" % (key, cfg.get(key, "")))
    # Zachowaj nieznane klucze (np. przyszle opcje analizy MUX),
    # zeby zapis z GUI ich nie kasowal.
    for key in sorted(cfg):
        if key not in known:
            lines.append("%s=%s" % (key, cfg[key]))
    tmp = CONF + ".tmp"
    with open(tmp, "w") as f:
        f.write("\n".join(lines) + "\n")
    os.chmod(tmp, 0o600)
    os.rename(tmp, CONF)


class DecoderMonitoringSetup(Screen, ConfigListScreen):
    skin = """
    <screen name="DecoderMonitoringSetup" position="center,center" size="820,560" title="DecoderMonitoring">
      <widget name="config" position="20,20" size="780,440" scrollbarMode="showOnDemand" />
      <widget source="key_red" render="Label" position="20,500" size="240,40" font="Regular;22" halign="center" valign="center" backgroundColor="#9f1313" foregroundColor="#ffffff" />
      <widget source="key_green" render="Label" position="290,500" size="240,40" font="Regular;22" halign="center" valign="center" backgroundColor="#1f771f" foregroundColor="#ffffff" />
    </screen>
    """

    def __init__(self, session):
        Screen.__init__(self, session)
        self.setTitle("DecoderMonitoring")
        cfg = _read_conf()
        self._cfg = cfg
        try:
            port = int(cfg["port"])
        except ValueError:
            port = 1883
        try:
            interval = int(cfg["interval"])
        except ValueError:
            interval = 60
        from Components.config import ConfigNothing
        self.enabled = ConfigYesNo(default=cfg.get("enabled", "true") != "false")
        self.host = ConfigText(default=cfg["host"], fixed_size=False)
        self.port = ConfigInteger(default=port, limits=(1, 65535))
        self.username = ConfigText(default=cfg["username"], fixed_size=False)
        self.client_id = ConfigText(default=cfg["client_id"], fixed_size=False)
        self.interval = ConfigInteger(default=min(600, max(15, interval)), limits=(15, 600))
        self.password = ConfigPassword(default=cfg["password"], fixed_size=False)
        self.category_toggles = {}
        for key, label in CATEGORY_TOGGLES:
            self.category_toggles[key] = ConfigYesNo(default=cfg.get(key, "true") != "false")
        self.sensor_toggles = {}
        for key, label in SENSOR_TOGGLES:
            default = "true" if key in DEFAULT_ON else "false"
            self.sensor_toggles[key] = ConfigYesNo(default=cfg.get("send_" + key, default) != "false")
        self.list = [
            getConfigListEntry("Włączone", self.enabled),
            getConfigListEntry("Host brokera MQTT", self.host),
            getConfigListEntry("Port", self.port),
            getConfigListEntry("Użytkownik", self.username),
            getConfigListEntry("Hasło MQTT", self.password),
            getConfigListEntry("Client ID", self.client_id),
            getConfigListEntry("Interwał wysyłki (sekund)", self.interval),
        ]
        for key, label in CATEGORY_TOGGLES:
            self.list.append(getConfigListEntry(label, self.category_toggles[key]))
        for key, label in SENSOR_TOGGLES:
            self.list.append(getConfigListEntry("Wysyłaj: " + label, self.sensor_toggles[key]))
        ConfigListScreen.__init__(self, self.list, session=session)
        for cat_key, label in CATEGORY_TOGGLES:
            self.category_toggles[cat_key].addNotifier(
                lambda cfg, cat=cat_key: self._category_changed(cat, cfg.value),
                initial_call=False)
        self["key_red"] = StaticText("Anuluj")
        self["key_green"] = StaticText("Zapisz")
        self["actions"] = ActionMap(
            ["SetupActions", "ColorActions"],
            {"cancel": self.cancel, "red": self.cancel,
             "green": self.save},
            -2)

    def _category_changed(self, cat_key, value):
        members = {
            "cat_system": ["cpu_percent","cpu_temp_c","cpu_freq_mhz","ram_used_percent","ram_available_mb","swap_used_percent","swap_used_mb","swap_total_mb","load1","load5","load15","openatv_version","image_slot","uptime_h","process_count"],
            "cat_dvbt2": ["tuner_snr_percent","tuner_snr_db","tuner_agc_percent","tuner_ber","tuner_lock","tuner_frequency_mhz"],
            "cat_disks": ["disk_root_used_percent","disk_hdd_free_gb","usb_used_percent","usb_total_gb","usb_free_gb","recordings_count"],
            "cat_updates": ["updates_available","updates_count"],
            "cat_network": ["network_rx_kbps","network_tx_kbps","wifi_signal_dbm","ip_address","link_speed_mbps","gateway_ping_ms"],
            "cat_tv": ["standby","current_channel","current_program","volume","muted","recording","timers_count"],
        }
        for key in members.get(cat_key, []):
            if key in self.sensor_toggles:
                self.sensor_toggles[key].value = bool(value)
        try:
            self["config"].invalidate()
        except Exception:
            pass

    def save(self):
        cfg = dict(self._cfg)
        cfg["enabled"] = "true" if self.enabled.value else "false"
        cfg["host"] = str(self.host.value).strip()
        cfg["port"] = str(int(self.port.value))
        cfg["username"] = str(self.username.value).strip()
        cfg["password"] = str(self.password.value)
        cfg["client_id"] = str(self.client_id.value).strip() or "decodermonitoring"
        cfg["interval"] = str(int(self.interval.value))
        for key, label in CATEGORY_TOGGLES:
            cfg[key] = "true" if self.category_toggles[key].value else "false"
        for key, label in SENSOR_TOGGLES:
            cfg["send_" + key] = "true" if self.sensor_toggles[key].value else "false"
        try:
            _write_conf(cfg)
            subprocess.Popen(["/etc/init.d/decodermonitoring", "restart"])
        except Exception:
            pass
        self.close()

    def cancel(self):
        self.close()


class DecoderMonitoringChangelog(Screen):
    skin = """
    <screen name="DecoderMonitoringChangelog" position="center,center" size="900,600" title="DecoderMonitoring - co nowego">
      <widget name="text" position="25,25" size="850,490" font="Regular;24" />
      <widget source="key_green" render="Label" position="330,535" size="240,40" font="Regular;22" halign="center" valign="center" backgroundColor="#1f771f" foregroundColor="#ffffff" />
    </screen>
    """

    def __init__(self, session):
        Screen.__init__(self, session)
        self.setTitle("DecoderMonitoring - co nowego")
        self["text"] = ScrollLabel(CHANGELOG)
        self["key_green"] = StaticText("Zamknij")
        self["actions"] = ActionMap(
            ["SetupActions", "ColorActions", "DirectionActions"],
            {"cancel": self.close, "green": self.close, "ok": self.close,
             "up": self["text"].pageUp, "down": self["text"].pageDown},
            -2)


def _session_start(session=None, **kwargs):
    try:
        seen = str(config.plugins.decodermonitoring.last_seen_version.value)
        if session is not None and seen != VERSION:
            config.plugins.decodermonitoring.last_seen_version.value = VERSION
            config.plugins.decodermonitoring.last_seen_version.save()
            configfile.save()
            session.open(DecoderMonitoringChangelog)
    except Exception:
        pass


def _open_setup(session, **kwargs):
    session.open(DecoderMonitoringSetup)


def Plugins(**kwargs):
    return [
        PluginDescriptor(
            name="DecoderMonitoring",
            description="Ustawienia wysyłki danych dekodera do Home Assistant (MQTT)",
            where=PluginDescriptor.WHERE_PLUGINMENU,
            icon="plugin.png",
            fnc=_open_setup,
        ),
        PluginDescriptor(
            where=PluginDescriptor.WHERE_SESSIONSTART,
            fnc=_session_start,
        ),
    ]

# DecoderControl - GUI ustawień sterowania dekoderem z Home Assistant.
from Plugins.Plugin import PluginDescriptor
from enigma import eTimer
from Components.config import (config, ConfigSubsection, ConfigYesNo,
                               ConfigInteger, ConfigText, ConfigSelection, getConfigListEntry, configfile)
from Components.ConfigList import ConfigListScreen
from Components.ActionMap import ActionMap
from Components.Sources.StaticText import StaticText
from Components.ScrollLabel import ScrollLabel
from Screens.Screen import Screen
import os
import subprocess

CONF = "/etc/decodercontrol.conf"
VERSION = "1.4"
CHANGELOG = """DecoderControl 1.4

- Naprawa odczytu wersji obrazu pozostałych slotów (układ rootsubdir na jednej partycji) — Home Assistant pokazuje teraz beta/stabilny przy każdym slocie, nie tylko bieżącym.

DecoderControl 1.3

- Home Assistant widzi teraz wersję obrazu w każdym slocie (beta czy stabilny) przy wyborze slotu.

DecoderControl 1.2

- Nowa opcja w ustawieniach: tryb wysyłania obrazu do Home Assistant — pełny strumień, transkodowany (płynniejszy, niższa jakość) albo tylko zdjęcia.

DecoderControl 1.1

- Naprawa startu programu: błąd zapisu usługi Avahi zatrzymywał sterowanie i przyciski w Home Assistant były niedostępne.
- Błąd Avahi nie zatrzymuje już programu.

DecoderControl 1.0

- Sterowanie dekoderem z Home Assistant: przyciski restart GUI, restart dekodera i przełączenie slotu.
- Obraz bieżącego kanału jako kamera w Home Assistant.
- Osobna wtyczka od DecoderMonitoring, który zajmuje się tylko monitoringiem.
- Ten ekran pokazuje się raz, przy pierwszym uruchomieniu po aktualizacji.
"""

config.plugins.decodercontrol = ConfigSubsection()
config.plugins.decodercontrol.last_seen_version = ConfigText(default="")


def _read_conf():
    cfg = {"enabled": "true", "port": "8089", "stream_mode": "full"}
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
    tmp = CONF + ".tmp"
    with open(tmp, "w") as f:
        for k in sorted(cfg):
            f.write("%s=%s\n" % (k, cfg[k]))
    os.chmod(tmp, 0o600)
    os.rename(tmp, CONF)


class DecoderControlSetup(ConfigListScreen, Screen):
    skin = """
    <screen name="DecoderControlSetup" position="center,center" size="900,600" title="DecoderControl">
      <widget name="config" position="25,25" size="850,490" scrollbarMode="showOnDemand" />
      <widget source="key_red" render="Label" position="25,535" size="240,40" font="Regular;22" halign="center" valign="center" backgroundColor="#9f1313" foregroundColor="#ffffff" />
      <widget source="key_green" render="Label" position="330,535" size="240,40" font="Regular;22" halign="center" valign="center" backgroundColor="#1f771f" foregroundColor="#ffffff" />
    </screen>
    """

    def __init__(self, session):
        Screen.__init__(self, session)
        self.setTitle("DecoderControl")
        cfg = _read_conf()
        self._cfg = cfg
        try:
            port = int(cfg["port"])
        except ValueError:
            port = 8089
        self.enabled = ConfigYesNo(default=cfg.get("enabled", "true") != "false")
        self.stream_mode = ConfigSelection(
            default=cfg.get("stream_mode", "full"),
            choices=[("full", "Pełny strumień (najlepsza jakość)"),
                     ("transcoded", "Transkodowany (płynniejszy obraz)"),
                     ("snapshot", "Tylko zdjęcia (bez wideo)")])
        self.port = ConfigInteger(default=port, limits=(1, 65535))
        self.list = [
            getConfigListEntry("Włączone (sterowanie z Home Assistant)", self.enabled),
            getConfigListEntry("Port HTTP", self.port),
            getConfigListEntry("Obraz do Home Assistant", self.stream_mode),
        ]
        ConfigListScreen.__init__(self, self.list, session=session)
        self["key_red"] = StaticText("Anuluj")
        self["key_green"] = StaticText("Zapisz")
        self["actions"] = ActionMap(
            ["SetupActions", "ColorActions"],
            {"cancel": self.cancel, "red": self.cancel, "green": self.save},
            -2)

    def save(self):
        cfg = dict(self._cfg)
        cfg["enabled"] = "true" if self.enabled.value else "false"
        cfg["port"] = str(int(self.port.value))
        cfg["stream_mode"] = str(self.stream_mode.value)
        try:
            _write_conf(cfg)
            subprocess.Popen(["/etc/init.d/decodercontrol", "restart"])
        except Exception:
            pass
        self.close()

    def cancel(self):
        self.close()


class DecoderControlChangelog(Screen):
    skin = """
    <screen name="DecoderControlChangelog" position="center,center" size="900,600" title="DecoderControl - co nowego">
      <widget name="text" position="25,25" size="850,490" font="Regular;24" />
      <widget source="key_green" render="Label" position="330,535" size="240,40" font="Regular;22" halign="center" valign="center" backgroundColor="#1f771f" foregroundColor="#ffffff" />
    </screen>
    """

    def __init__(self, session):
        Screen.__init__(self, session)
        self.setTitle("DecoderControl - co nowego")
        self["text"] = ScrollLabel(CHANGELOG)
        self["key_green"] = StaticText("Zamknij")
        self.onClose.append(self._mark_seen)
        self["actions"] = ActionMap(
            ["OkCancelActions", "ColorActions", "DirectionActions"],
            {"cancel": self.close, "green": self.close, "red": self.close, "ok": self.close,
             "up": self["text"].pageUp, "down": self["text"].pageDown},
            -2)

    def _mark_seen(self):
        try:
            config.plugins.decodercontrol.last_seen_version.value = VERSION
            config.plugins.decodercontrol.last_seen_version.save()
            configfile.save()
        except Exception:
            pass


_changelog_timer = None


def _session_start(session=None, **kwargs):
    global _changelog_timer
    try:
        seen = str(config.plugins.decodercontrol.last_seen_version.value)
        if session is not None and seen != VERSION:
            def _show():
                try:
                    session.open(DecoderControlChangelog)
                except Exception:
                    pass
            _changelog_timer = eTimer()
            _changelog_timer.callback.append(_show)
            _changelog_timer.start(20000, True)
    except Exception:
        pass


def _open_setup(session, **kwargs):
    session.open(DecoderControlSetup)


def Plugins(**kwargs):
    return [
        PluginDescriptor(
            name="DecoderControl",
            description="Sterowanie dekoderem z Home Assistant (restart, slot, kamera)",
            where=PluginDescriptor.WHERE_PLUGINMENU,
            icon="plugin.png",
            fnc=_open_setup),
        PluginDescriptor(
            where=PluginDescriptor.WHERE_SESSIONSTART,
            fnc=_session_start),
    ]

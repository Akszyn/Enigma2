# NightDarkStandby - wersja testowa z GUI ustawień.
# W czuwaniu, od zachodu do wschodu słońca w ramach godzinowych,
# gasnie wyswietlacz i LED. Wlaczony dekoder: jasnosc normalna.
from enigma import eDBoxLCD, eTimer
from Plugins.Plugin import PluginDescriptor
from Components.config import (config, configfile, ConfigSubsection, ConfigYesNo,
                               ConfigInteger, ConfigText, getConfigListEntry)
from Components.ConfigList import ConfigListScreen
from Components.ActionMap import ActionMap
from Components.Sources.StaticText import StaticText
from Components.ScrollLabel import ScrollLabel
from Screens.Screen import Screen
from Screens import Standby
import datetime
import math
import threading

config.plugins.nightdarkstandby = ConfigSubsection()
config.plugins.nightdarkstandby.enabled = ConfigYesNo(default=True)
config.plugins.nightdarkstandby.start_hour = ConfigInteger(default=17, limits=(0, 23))
config.plugins.nightdarkstandby.end_hour = ConfigInteger(default=9, limits=(0, 23))
config.plugins.nightdarkstandby.latitude = ConfigText(default="53.43", fixed_size=False)
config.plugins.nightdarkstandby.longitude = ConfigText(default="14.55", fixed_size=False)
config.plugins.nightdarkstandby.delay_minutes = ConfigInteger(default=0, limits=(0, 120))
config.plugins.nightdarkstandby.check_seconds = ConfigInteger(default=30, limits=(5, 600))
config.plugins.nightdarkstandby.last_seen_version = ConfigText(default="", fixed_size=False)

VERSION = "2.1"
CHANGELOG = """NightDarkStandby 2.1

- Poprawiono pokazywanie tego ekranu: pojawia się kilka sekund po starcie interfejsu, a wersja zapisuje się dopiero po jego zamknięciu.

2.0

- Dodano ekran ustawień (GUI) w menu wtyczek: włączona/wyłączona, godziny graniczne, współrzędne geograficzne, wygaszenie po wejściu w czuwanie oraz sprawdzanie co ile sekund.
- Wtyczka wyświetla się na liście wtyczek i ma własną ikonę: biały dekoder ze srebrnym księżycem i literami Zzz.
- Ten ekran pokazuje się raz, przy pierwszym uruchomieniu po aktualizacji.

1.1
- Zmieniono górną granicę ciemnego trybu z 7:00 na 9:00. Podświetlenie wraca o wschodzie słońca, najpóźniej o 9:00.

1.0
- Pierwsza wersja w feedzie.
- Wyświetlacz i dioda LED gasną w trybie czuwania od zachodu do wschodu słońca, w ramach 17:00-7:00.
- Sprawdzanie stanu co 30 sekund.
"""

LEDS = (("lcd_ledstandbycolor", "/proc/stb/fp/ledstandbycolor"),
        ("lcd_ledpowercolor", "/proc/stb/fp/ledpowercolor"))

_state = None
_day_led = {}
_standby_since = None


def _cfg():
    c = config.plugins.nightdarkstandby
    try:
        lat = float(str(c.latitude.value).replace(",", "."))
    except ValueError:
        lat = 53.43
    try:
        lon = float(str(c.longitude.value).replace(",", "."))
    except ValueError:
        lon = 14.55
    return bool(c.enabled.value), int(c.start_hour.value), int(c.end_hour.value), lat, lon, int(c.delay_minutes.value)


def _in_standby():
    return Standby.inStandby is not None


def _is_night():
    enabled, start_hour, end_hour, lat_deg, lon_deg, _delay = _cfg()
    if not enabled:
        return False
    now = datetime.datetime.now()
    if start_hour <= end_hour:
        in_frame = start_hour <= now.hour < end_hour
    else:
        in_frame = now.hour >= start_hour or now.hour < end_hour
    if not in_frame:
        return False
    utc = datetime.datetime.utcnow()
    day = utc.timetuple().tm_yday
    decl = math.radians(-23.44 * math.cos(math.radians(360.0 / 365 * (day + 10))))
    solar_time = utc.hour + utc.minute / 60.0 + lon_deg / 15.0
    hour_angle = math.radians(15 * (solar_time - 12))
    lat = math.radians(lat_deg)
    elevation = math.asin(
        math.sin(lat) * math.sin(decl)
        + math.cos(lat) * math.cos(decl) * math.cos(hour_angle)
    )
    return math.degrees(elevation) < -0.833


def _set_led(off):
    usage = getattr(config, "usage", None)
    for name, path in LEDS:
        item = getattr(usage, name, None) if usage is not None else None
        if item is not None and name not in _day_led \
                and str(item.value) != "0":
            _day_led[name] = item.value
        value = "0" if off else _day_led.get(name, "3" if "standby" in name else "1")
        if item is not None:
            try:
                item.value = value
            except Exception:
                pass
        try:
            with open(path, "w") as handle:
                handle.write(str(value))
        except Exception:
            pass


def _set_display(off):
    if off:
        eDBoxLCD.getInstance().setLCDBrightness(0)
    else:
        name = "standby" if _in_standby() else "bright"
        item = getattr(getattr(config, "lcd", None), name, None)
        if item is not None:
            item.apply()


def _apply_now():
    global _state
    night = _is_night() and _in_standby()
    _state = night
    _set_display(night)
    _set_led(night)


def _tick():
    global _state, _standby_since
    try:
        if _in_standby():
            if _standby_since is None:
                _standby_since = datetime.datetime.now()
        else:
            _standby_since = None
        delay = _cfg()[5]
        waited = (_standby_since is not None and
                  (datetime.datetime.now() - _standby_since).total_seconds() >= delay * 60)
        night = _is_night() and _in_standby() and waited
        if night != _state:
            _state = night
            _set_display(night)
            _set_led(night)
    except Exception:
        pass
    try:
        interval = max(5, int(config.plugins.nightdarkstandby.check_seconds.value))
    except Exception:
        interval = 30
    threading.Timer(interval, _tick).start()


class NightDarkStandbySetup(Screen, ConfigListScreen):
    skin = """
    <screen name="NightDarkStandbySetup" position="center,center" size="820,520" title="NightDarkStandby">
      <widget name="config" position="20,20" size="780,400" scrollbarMode="showOnDemand" />
      <widget source="key_red" render="Label" position="20,460" size="240,40" font="Regular;22" halign="center" valign="center" backgroundColor="#9f1313" foregroundColor="#ffffff" />
      <widget source="key_green" render="Label" position="290,460" size="240,40" font="Regular;22" halign="center" valign="center" backgroundColor="#1f771f" foregroundColor="#ffffff" />
    </screen>
    """

    def __init__(self, session):
        Screen.__init__(self, session)
        self.setTitle("NightDarkStandby")
        c = config.plugins.nightdarkstandby
        self.list = [
            getConfigListEntry("Włączona", c.enabled),
            getConfigListEntry("Ciemno najwcześniej od godziny", c.start_hour),
            getConfigListEntry("Ciemno najpóźniej do godziny", c.end_hour),
            getConfigListEntry("Wygaszenie po wejściu w czuwanie (min)", c.delay_minutes),
            getConfigListEntry("Sprawdzanie co (sekund)", c.check_seconds),
            getConfigListEntry("Szerokość geograficzna", c.latitude),
            getConfigListEntry("Długość geograficzna", c.longitude),
        ]
        ConfigListScreen.__init__(self, self.list, session=session)
        self["key_red"] = StaticText("Anuluj")
        self["key_green"] = StaticText("Zapisz")
        self["actions"] = ActionMap(
            ["SetupActions", "ColorActions"],
            {"cancel": self.cancel, "red": self.cancel,
             "green": self.save, "ok": self.save},
            -2)

    def save(self):
        for entry in self.list:
            entry[1].save()
        configfile.save()
        try:
            _apply_now()
        except Exception:
            pass
        self.close()

    def cancel(self):
        for entry in self.list:
            entry[1].cancel()
        self.close()


class NightDarkStandbyChangelog(Screen):
    skin = """
    <screen name="NightDarkStandbyChangelog" position="center,center" size="900,600" title="NightDarkStandby - co nowego">
      <widget name="text" position="25,25" size="850,490" font="Regular;24" />
      <widget source="key_green" render="Label" position="330,535" size="240,40" font="Regular;22" halign="center" valign="center" backgroundColor="#1f771f" foregroundColor="#ffffff" />
    </screen>
    """

    def __init__(self, session):
        Screen.__init__(self, session)
        self.setTitle("NightDarkStandby - co nowego")
        self["text"] = ScrollLabel(CHANGELOG)
        self["key_green"] = StaticText("Zamknij")
        self.onClose.append(self._mark_seen)
        self["actions"] = ActionMap(
            ["OkCancelActions", "ColorActions", "DirectionActions"],
            {"cancel": self._close, "green": self._close, "red": self._close, "ok": self._close,
             "up": self["text"].pageUp, "down": self["text"].pageDown},
            -1)

    def _mark_seen(self):
        try:
            config.plugins.nightdarkstandby.last_seen_version.value = VERSION
            config.plugins.nightdarkstandby.last_seen_version.save()
            configfile.save()
        except Exception:
            pass

    def _close(self):
        self.close()


_changelog_timer = None


def _session_start(session=None, **kwargs):
    global _changelog_timer
    _tick()
    try:
        seen = str(config.plugins.nightdarkstandby.last_seen_version.value)
        if session is not None and seen != VERSION:
            def _show():
                try:
                    session.open(NightDarkStandbyChangelog)
                except Exception:
                    pass
            _changelog_timer = eTimer()
            _changelog_timer.callback.append(_show)
            _changelog_timer.start(5000, True)
    except Exception:
        pass


def _open_setup(session, **kwargs):
    session.open(NightDarkStandbySetup)


def Plugins(**kwargs):
    return [
        PluginDescriptor(
            name="NightDarkStandby",
            description="Wyświetlacz i LED gasną w czuwaniu w nocy",
            where=PluginDescriptor.WHERE_PLUGINMENU,
            icon="plugin.png",
            fnc=_open_setup,
        ),
        PluginDescriptor(
            where=PluginDescriptor.WHERE_SESSIONSTART,
            fnc=_session_start,
        ),
    ]

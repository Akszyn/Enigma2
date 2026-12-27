# NightDarkStandby TEST - wymuszony tryb nocny niezaleznie od pory dnia.
# Do sprawdzenia, czy wyswietlacz i dioda gasna w czuwaniu.
# Po tescie zainstaluj wersje normalna 1.2.
# W czuwaniu, od zachodu do wschodu slonca (ramy 17:00-7:00),
# gasnie wyswietlacz i LED. Wlaczony dekoder: jasnosc normalna.
from enigma import eDBoxLCD
from Plugins.Plugin import PluginDescriptor
from Components.config import config
from Screens import Standby
import datetime
import math
import threading

LAT, LON = 53.43, 14.55          # Szczecin
START_HOUR, END_HOUR = 17, 7     # ramy godzinowe
# Pary: ustawienie OpenATV -> plik sterownika LED na SF8008.
LEDS = (("lcd_ledstandbycolor", "/proc/stb/fp/ledstandbycolor"),
        ("lcd_ledpowercolor", "/proc/stb/fp/ledpowercolor"))

_state = None        # ostatni stan: True = nocne czuwanie
_day_led = {}        # zapamietane dzienne kolory LED


def _in_standby():
    # Standby.inStandby zmienia sie przy kazdym czuwaniu, wiec trzeba
    # czytac je na biezaco z modulu, a nie importowac raz na gorze pliku.
    return Standby.inStandby is not None


def _is_night():
    """TEST: zawsze noc, niezaleznie od pory dnia."""
    return True
    # ponizej oryginalna logika (nieosiagalna w wersji testowej)
    now = datetime.datetime.now()
    if not (now.hour >= START_HOUR or now.hour < END_HOUR):
        return False
    # Proste przyblizenie polozenia Slonca, dokladnosc co do kilku minut.
    utc = datetime.datetime.utcnow()
    day = utc.timetuple().tm_yday
    decl = math.radians(-23.44 * math.cos(math.radians(360.0 / 365 * (day + 10))))
    solar_time = utc.hour + utc.minute / 60.0 + LON / 15.0
    hour_angle = math.radians(15 * (solar_time - 12))
    lat = math.radians(LAT)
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
        # Przywroc jasnosc z ustawien OpenATV: czuwanie albo normalna.
        name = "standby" if _in_standby() else "bright"
        item = getattr(getattr(config, "lcd", None), name, None)
        if item is not None:
            item.apply()


def _tick():
    global _state
    try:
        night = _is_night() and _in_standby()
        if night != _state:
            _state = night
            _set_display(night)
            _set_led(night)
    except Exception:
        pass
    threading.Timer(30, _tick).start()


def Plugins(**kwargs):
    return PluginDescriptor(
        where=PluginDescriptor.WHERE_AUTOSTART,
        fnc=lambda session=None, **kw: _tick(),
    )

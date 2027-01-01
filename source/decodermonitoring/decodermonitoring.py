#!/usr/bin/env python3
"""Lekki monitor Octagona: /proc + OpenWebif -> MQTT (HA discovery) -> HA -> Influx -> Grafana.
Bez zależności: czysty socket, MQTT 3.1.1 QoS 0. Konfiguracja: /etc/decodermonitoring.conf
(format klucz=wartosc, prawa 600). Podgląd: --dry-run wypisuje JSON i discovery.
"""
import json, os, re, socket, struct, subprocess, sys, threading, time, urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

VERSION = "3.0"
CONF = os.environ.get("DEKODER_MONITOR_CONF", "/etc/decodermonitoring.conf")
LAMEDB = os.environ.get("DEKODER_MONITOR_LAMEDB", "/etc/enigma2/lamedb")
STATE_TOPIC = "dekoder/system/state"
MUX_STATE_TOPIC = "dekoder/mux/%s/state"  # % slug multipleksu, np. mux2

# klucz, nazwa PL, jednostka, device_class, ikona, typ encji HA, kategoria HA
# kategoria None = sekcja Sensory, "diagnostic" = sekcja Diagnostyka
SENSORS = [
    ("cpu_percent", "CPU", "%", None, "mdi:cpu-64-bit", "sensor", None),
    ("cpu_temp_c", "Temperatura CPU", "°C", "temperature", "mdi:thermometer", "sensor", None),
    ("cpu_freq_mhz", "Częstotliwość CPU", "MHz", "frequency", "mdi:speedometer", "sensor", "diagnostic"),
    ("ram_used_percent", "RAM", "%", None, "mdi:memory", "sensor", None),
    ("ram_available_mb", "RAM wolny", "MB", "data_size", "mdi:memory", "sensor", "diagnostic"),
    ("swap_used_percent", "Swap", "%", None, "mdi:swap-horizontal", "sensor", "diagnostic"),
    ("swap_used_mb", "Swap użyty", "MB", "data_size", "mdi:swap-horizontal", "sensor", "diagnostic"),
    ("swap_total_mb", "Swap rozmiar", "MB", "data_size", "mdi:swap-horizontal", "sensor", "diagnostic"),
    ("load1", "Load 1m", None, None, "mdi:gauge", "sensor", "diagnostic"),
    ("load5", "Load 5m", None, None, "mdi:gauge", "sensor", "diagnostic"),
    ("load15", "Load 15m", None, None, "mdi:gauge", "sensor", "diagnostic"),
    ("disk_root_used_percent", "Dysk root", "%", None, "mdi:harddisk", "sensor", None),
    ("disk_hdd_free_gb", "Wolne /media/hdd", "GB", "data_size", "mdi:harddisk", "sensor", "diagnostic"),
    ("usb_used_percent", "Pendrive /media/usb", "%", None, "mdi:usb-flash-drive", "sensor", None),
    ("usb_total_gb", "Pendrive rozmiar", "GB", "data_size", "mdi:usb-flash-drive", "sensor", "diagnostic"),
    ("usb_free_gb", "Pendrive wolne", "GB", "data_size", "mdi:usb-flash-drive", "sensor", "diagnostic"),
    ("tuner_snr_percent", "Tuner SNR", "%", None, "mdi:signal", "sensor", "diagnostic"),
    ("tuner_snr_db", "Tuner SNR dB", "dB", "signal_strength", "mdi:signal", "sensor", None),
    ("tuner_agc_percent", "Tuner AGC", "%", None, "mdi:signal-variant", "sensor", "diagnostic"),
    ("tuner_ber", "Tuner BER", None, None, "mdi:signal-off", "sensor", "diagnostic"),
    ("tuner_lock", "Tuner lock", None, "connectivity", "mdi:lock-check", "binary_sensor", None),
    ("current_mux", "Aktualny MUX", None, None, "mdi:antenna", "sensor", None),
    ("openatv_version", "Wersja OpenATV", None, None, "mdi:information-outline", "sensor", "diagnostic"),
    ("image_slot", "Slot obrazu", None, None, "mdi:layers-outline", "sensor", "diagnostic"),
    ("uptime_h", "Uptime", "h", "duration", "mdi:timer-outline", "sensor", "diagnostic"),
    ("updates_available", "Aktualizacja Enigmy", None, "update", "mdi:package-up", "binary_sensor", None),
    ("standby", "Czuwanie", None, None, "mdi:power-sleep", "binary_sensor", None),
    ("current_channel", "Aktualny kanał", None, None, "mdi:television", "sensor", None),
    ("current_program", "Aktualny program", None, None, "mdi:television-guide", "sensor", None),
    ("volume", "Głośność", "%", None, "mdi:volume-high", "sensor", "diagnostic"),
    ("muted", "Wyciszenie", None, None, "mdi:volume-mute", "binary_sensor", "diagnostic"),
    ("recording", "Nagrywanie", None, None, "mdi:record-rec", "binary_sensor", None),
    ("network_rx_kbps", "Sieć odbiór", "kbit/s", "data_rate", "mdi:download-network", "sensor", "diagnostic"),
    ("network_tx_kbps", "Sieć wysyłka", "kbit/s", "data_rate", "mdi:upload-network", "sensor", "diagnostic"),
    ("wifi_signal_dbm", "Sygnał WiFi", "dBm", "signal_strength", "mdi:wifi", "sensor", "diagnostic"),
    ("ip_address", "Adres IP", None, None, "mdi:ip-network", "sensor", "diagnostic"),
    ("tuner_frequency_mhz", "Częstotliwość tunera", "MHz", "frequency", "mdi:antenna", "sensor", "diagnostic"),
    ("timers_count", "Timery nagrywania", None, None, "mdi:timer", "sensor", "diagnostic"),
    ("recordings_count", "Nagrania na dysku", None, None, "mdi:folder-play", "sensor", "diagnostic"),
    ("process_count", "Liczba procesów", None, None, "mdi:format-list-numbered", "sensor", "diagnostic"),
    ("link_speed_mbps", "Prędkość łącza LAN", "Mbit/s", "data_rate", "mdi:ethernet", "sensor", "diagnostic"),
    ("gateway_ping_ms", "Ping do routera", "ms", "duration", "mdi:router-network", "sensor", "diagnostic"),
    ("updates_count", "Pakiety do aktualizacji", None, None, "mdi:package-up", "sensor", "diagnostic"),
]
TEXT_KEYS = {"openatv_version","current_channel","current_program","ip_address","current_mux"}
DEFAULT_ON = {key for key, *_ in SENSORS} - {'network_tx_kbps', 'ip_address', 'current_channel', 'current_program', 'volume', 'timers_count', 'recording', 'wifi_signal_dbm', 'muted', 'network_rx_kbps', 'tuner_frequency_mhz', 'standby', 'process_count', 'recordings_count', 'link_speed_mbps'}
CATEGORIES = {'cat_system': ['cpu_percent', 'cpu_temp_c', 'cpu_freq_mhz', 'ram_used_percent', 'ram_available_mb', 'swap_used_percent', 'swap_used_mb', 'swap_total_mb', 'load1', 'load5', 'load15', 'openatv_version', 'image_slot', 'uptime_h', 'process_count'], 'cat_dvbt2': ['tuner_snr_percent', 'tuner_snr_db', 'tuner_agc_percent', 'tuner_ber', 'tuner_lock', 'tuner_frequency_mhz'], 'cat_disks': ['disk_root_used_percent', 'disk_hdd_free_gb', 'usb_used_percent', 'usb_total_gb', 'usb_free_gb', 'recordings_count'], 'cat_updates': ['updates_available', 'updates_count'], 'cat_network': ['network_rx_kbps', 'network_tx_kbps', 'wifi_signal_dbm', 'ip_address', 'link_speed_mbps', 'gateway_ping_ms'], 'cat_tv': ['standby', 'current_channel', 'current_program', 'volume', 'muted', 'recording', 'timers_count']}

def categories():
    """Kategorie statyczne + dynamiczna kategoria analizy MUX (encje per
    multipleks zależą od lamedb, więc nie da się ich wpisać na sztywno)."""
    cats = dict(CATEGORIES)
    cats['cat_mux'] = ['current_mux'] + [k for k, *_ in mux_sensors()]
    return cats

def _default_on(key):
    if key in DEFAULT_ON:
        return True
    # Analiza MUX: główne miary (SNR dB i BER) włączone domyślnie,
    # SNR % i AGC per MUX domyślnie wyłączone (jak inne dodatkowe czujniki).
    return bool(re.match(r'^(mux\d+|f[\d_]+mhz)_(snr_db|ber)$', key))

def enabled_keys(cfg):
    keys=set()
    cats = categories()
    disabled_cats = {c for c in cats if cfg.get(c, "true") == "false"}
    cat_of = {k: c for c, ks in cats.items() for k in ks}
    all_keys = [key for key, *_ in SENSORS] + [key for key, *_ in mux_sensors()]
    for key in all_keys:
        if cat_of.get(key) in disabled_cats:
            continue
        default = "true" if _default_on(key) else "false"
        if cfg.get("send_"+key, default) != "false":
            keys.add(key)
    return keys


MQTT_CATEGORIES = {"cat_dvbt2", "cat_mux", "cat_tv"}

def mqtt_keys(cfg):
    """Czujniki wysyłane przez MQTT: antena/MUX i TV (push, retained).
    Podzespoły idą endpointem HTTP do integracji HACS, więc encje
    w HA się nie dublują."""
    cats = categories()
    mqtt = {k for c in MQTT_CATEGORIES for k in cats.get(c, [])}
    return enabled_keys(cfg) & mqtt

def http_keys(cfg):
    """Czujniki endpointu HTTP (HACS): podzespoły dekodera."""
    return enabled_keys(cfg) - mqtt_keys(cfg)


def read_conf():
    cfg = {"host": "192.168.1.10", "port": "1883", "username": "", "password": "",
           "client_id": "decodermonitoring", "interval": "60",
           "mux_scan_enabled": "true", "mux_scan_start_hour": "0",
           "mux_scan_end_hour": "0", "mux_scan_interval_min": "60",
           "http_enabled": "true", "http_port": "8088"}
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

def cpu_percent(sample=1.0):
    def snap():
        with open("/proc/stat") as f:
            p = [int(x) for x in f.readline().split()[1:]]
        idle = p[3] + (p[4] if len(p) > 4 else 0)
        return sum(p), idle
    try:
        t1, i1 = snap(); time.sleep(sample); t2, i2 = snap()
    except Exception:
        return None
    dt, di = t2 - t1, i2 - i1
    return round(100.0 * (dt - di) / dt, 1) if dt > 0 else 0.0

def meminfo():
    d = {}
    with open("/proc/meminfo") as f:
        for line in f:
            k, _, rest = line.partition(":")
            parts = rest.split()
            if parts:
                d[k] = int(parts[0])  # kB
    total = d.get("MemTotal", 0)
    avail = d.get("MemAvailable", d.get("MemFree", 0))
    used_pct = round(100.0 * (total - avail) / total, 1) if total else None
    swap_total = d.get("SwapTotal", 0)
    swap_free = d.get("SwapFree", 0)
    swap_used = max(0, swap_total - swap_free)
    swap_pct = round(100.0 * swap_used / swap_total, 1) if swap_total else 0.0
    return {
        "ram_used_percent": used_pct,
        "ram_available_mb": round(avail / 1024),
        "swap_used_percent": swap_pct,
        "swap_used_mb": round(swap_used / 1024),
        "swap_total_mb": round(swap_total / 1024),
    }

def hisi_pm_cpu():
    try:
        with open("/proc/hisi/msp/pm_cpu") as f:
            return f.read()
    except OSError:
        return ""

def cpu_temp(pm_cpu=""):
    # Octagon SF8008 / HiSilicon: "Tsensor: temperature = 49 degree"
    m = re.search(r"Tsensor:\s*temperature\s*=\s*(\d+(?:\.\d+)?)", pm_cpu)
    if m:
        c = float(m.group(1))
        if 0 < c < 150:
            return round(c, 1)
    # Inne dekodery Enigma2 wystawiają temperaturę w /proc/stb/fp.
    for path in ("/proc/stb/fp/temp_sensor_avs", "/proc/stb/fp/temp_sensor"):
        try:
            with open(path) as f:
                c = float(f.read().strip())
            if 0 < c < 150:
                return round(c, 1)
        except (OSError, ValueError):
            continue
    # Standardowy Linux: strefy termiczne w sysfs.
    best = None
    for base in ("/sys/class/thermal", "/sys/devices/virtual/thermal"):
        try:
            zones = sorted(os.listdir(base))
        except OSError:
            continue
        for z in zones:
            if not z.startswith("thermal_zone"):
                continue
            try:
                with open(os.path.join(base, z, "temp")) as f:
                    v = int(f.read().strip())
            except (OSError, ValueError):
                continue
            c = v / 1000.0 if v > 1000 else float(v)
            if 0 < c < 150 and (best is None or c > best):
                best = c
    return round(best, 1) if best is not None else None

def cpu_freq_mhz(pm_cpu=""):
    # SF8008: "CPU: freq = 400000(kHz), current volt = 980(mv)"
    m = re.search(r"freq\s*=\s*(\d+)\s*\(kHz\)", pm_cpu)
    if m:
        return round(int(m.group(1)) / 1000)
    for path in ("/sys/devices/system/cpu/cpu0/cpufreq/scaling_cur_freq",
                 "/sys/devices/system/cpu/cpufreq/policy0/scaling_cur_freq"):
        try:
            with open(path) as f:
                return round(int(f.read().strip()) / 1000)
        except (OSError, ValueError):
            continue
    return None

def disk(path):
    """Zwraca (zajętość %, wolne GB, rozmiar GB)."""
    try:
        s = os.statvfs(path)
    except OSError:
        return None, None, None
    total = s.f_blocks * s.f_frsize
    free = s.f_bavail * s.f_frsize
    used_pct = round(100.0 * (total - free) / total, 1) if total else None
    return used_pct, round(free / 1e9, 2), round(total / 1e9, 2)

def mounted_disk(path):
    """Jak disk(), ale None, gdy ścieżka nie jest osobnym punktem montowania
    (np. /media/usb bez pendrive'a pokazuje mały tmpfs /media)."""
    try:
        with open("/proc/mounts") as f:
            mounts = [line.split()[1] for line in f if len(line.split()) > 1]
    except OSError:
        mounts = []
    if path not in mounts:
        return None, None, None
    return disk(path)

def number(value):
    """Wyciąga liczbę z wartości OpenWebif typu '87%', '13.98 dB', 0, ''."""
    if value is None or value == "":
        return None
    if isinstance(value, (int, float)):
        return float(value)
    m = re.search(r"-?\d+(?:[.,]\d+)?", str(value))
    return float(m.group(0).replace(",", ".")) if m else None

def tuner_signal():
    """Jakość sygnału aktywnego tunera z lokalnego OpenWebif.
    W czuwaniu pola są puste -> None, a lock=False."""
    out = {"tuner_snr_percent": None, "tuner_snr_db": None,
           "tuner_agc_percent": None, "tuner_ber": None, "tuner_lock": False}
    try:
        with urllib.request.urlopen("http://127.0.0.1/api/tunersignal", timeout=3) as r:
            data = json.loads(r.read().decode("utf-8", "replace"))
    except Exception:
        return out
    snr = number(data.get("snr"))
    out["tuner_snr_percent"] = round(snr, 1) if snr is not None else None
    snr_db = number(data.get("snr_db"))
    out["tuner_snr_db"] = round(snr_db, 2) if snr_db is not None else None
    agc = number(data.get("agc"))
    out["tuner_agc_percent"] = round(agc, 1) if agc is not None else None
    ber = number(data.get("ber"))
    out["tuner_ber"] = int(ber) if ber is not None else None
    # OpenWebif nie zwraca osobnego pola lock; niepusty SNR przy wyłączonym
    # czuwaniu oznacza zablokowany sygnał.
    out["tuner_lock"] = bool(snr is not None and str(data.get("inStandby")).lower() != "true")
    return out

# --- analiza MUX: mapa transponderów z lamedb, pomiary per multipleks ---
# Znane polskie multipleksy naziemne (częstotliwość MHz -> nazwa).
# Inne częstotliwości nazywamy po prostu "602 MHz" itd.
KNOWN_MUX = {602.0: "MUX-1", 578.0: "MUX-2", 690.0: "MUX-3",
             634.0: "MUX-6", 184.5: "MUX-8"}
# Polski MUX-4 (546 MHz) jest kodowany i nie wchodzi do analizy wolnych
# multipleksów; pozostałe transpondery naziemne z lamedb bierzemy wszystkie.
SKIP_FREQ_MHZ = {546.0}
# Typy usług telewizyjnych w lamedb (dziesiętnie), które nadają się na
# reprezentanta multipleksu przy nocnym przeglądzie.
TV_SERVICE_TYPES = {1, 17, 22, 25, 31}
MUX_FIELDS = [  # pole, przyrostek nazwy, jednostka, device_class, ikona, kategoria HA
    ("snr_db", "SNR", "dB", "signal_strength", "mdi:signal", None),
    ("ber", "BER", None, None, "mdi:signal-off", "diagnostic"),
    ("snr_percent", "SNR %", "%", None, "mdi:signal", "diagnostic"),
    ("agc_percent", "AGC", "%", None, "mdi:signal-variant", "diagnostic"),
]
_mux_cache = {"mtime": None, "muxes": []}

def _mux_slug(name, freq_mhz):
    if name.startswith("MUX-"):
        return "mux" + name.split("-", 1)[1]
    return "f%smhz" % ("%g" % freq_mhz).replace(".", "_")

def parse_lamedb(path=None):
    """Czyta /etc/enigma2/lamedb i zwraca listę multipleksów naziemnych:
    [{slug, name, freq_mhz, namespace, tsid, onid, rep_sref, rep_name}].
    Reprezentant = pierwszy kanał TV z danego transpondera (do zapu nocą).
    Serviceref budujemy z danych lamedb (typ usługi dziesiętnie -> hex),
    nic nie jest wpisane na sztywno pod konkretny dekoder."""
    path = path or LAMEDB
    transponders = {}  # (namespace, tsid, onid) -> freq_mhz
    services = []      # (sid, namespace, tsid, onid, type, name)
    try:
        with open(path, encoding="utf-8", errors="replace") as f:
            lines = [l.rstrip("\n") for l in f]
    except OSError:
        return []
    section = None
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        i += 1
        if line in ("transponders", "services"):
            section = line
            continue
        if line == "end":
            section = None
            continue
        if section == "transponders" and ":" in line and not line.startswith("t "):
            parts = line.split(":")
            if len(parts) == 3 and i < len(lines):
                detail = lines[i].strip()
                i += 1
                # Linia szczegółów: "t <freq Hz>:..." dla naziemnych,
                # "s ..." satelita, "c ..." kablówka - bierzemy tylko "t".
                if detail.startswith("t "):
                    try:
                        freq_mhz = int(detail[2:].split(":")[0]) / 1e6
                    except ValueError:
                        continue
                    key = tuple(int(p, 16) for p in parts)
                    transponders[key] = freq_mhz
        elif section == "services" and line.count(":") >= 5:
            parts = line.split(":")
            name = lines[i].strip() if i < len(lines) else ""
            i += 1
            # Po nazwie może iść linia "p:<provider>,..." - pomiń ją.
            if i < len(lines) and lines[i].strip().startswith("p:"):
                i += 1
            try:
                sid = int(parts[0], 16)
                namespace = int(parts[1], 16)
                tsid = int(parts[2], 16)
                onid = int(parts[3], 16)
                stype = int(parts[4])
            except ValueError:
                continue
            services.append((sid, namespace, tsid, onid, stype, name))
    muxes = []
    for (namespace, tsid, onid), freq_mhz in transponders.items():
        if freq_mhz in SKIP_FREQ_MHZ:
            continue
        rep = None
        for sid, ns, ts, on, stype, name in services:
            if (ns, ts, on) == (namespace, tsid, onid) and stype in TV_SERVICE_TYPES:
                rep = (sid, stype, name)
                break
        if rep is None:
            continue  # transponder bez kanału TV (np. same dane/radio)
        name = KNOWN_MUX.get(freq_mhz) or ("%g MHz" % freq_mhz)
        sid, stype, rep_name = rep
        muxes.append({
            "slug": _mux_slug(name, freq_mhz), "name": name,
            "freq_mhz": freq_mhz, "namespace": namespace,
            "tsid": tsid, "onid": onid,
            "rep_sref": "1:0:%X:%X:%X:%X:%X:0:0:0:" % (stype, sid, tsid, onid, namespace),
            "rep_name": rep_name,
        })
    muxes.sort(key=lambda m: m["freq_mhz"])
    return muxes

def mux_list():
    """Lista multipleksów z cache (odświeżana, gdy lamedb się zmieni,
    np. po przeskanowaniu kanałów)."""
    try:
        mtime = os.path.getmtime(LAMEDB)
    except OSError:
        mtime = None
    if _mux_cache["mtime"] != mtime:
        _mux_cache["muxes"] = parse_lamedb()
        _mux_cache["mtime"] = mtime
    return _mux_cache["muxes"]

def mux_sensors():
    """Definicje encji per MUX w tym samym formacie co SENSORS:
    (klucz, nazwa, jednostka, device_class, ikona, komponent, kategoria HA)."""
    out = []
    for mux in mux_list():
        for field, suffix, unit, dclass, icon, category in MUX_FIELDS:
            out.append(("%s_%s" % (mux["slug"], field),
                        "%s %s" % (mux["name"], suffix),
                        unit, dclass, icon, "sensor", category))
    return out

def mux_for_sref(sref):
    """Multipleks bieżącego kanału na podstawie currservice_serviceref
    (format 1:0:<typ>:<sid>:<tsid>:<onid>:<namespace>:...)."""
    if not sref:
        return None
    parts = str(sref).split(":")
    if len(parts) < 7:
        return None
    try:
        tsid = int(parts[4], 16)
        onid = int(parts[5], 16)
        namespace = int(parts[6], 16)
    except ValueError:
        return None
    for mux in mux_list():
        if (mux["namespace"], mux["tsid"], mux["onid"]) == (namespace, tsid, onid):
            return mux
    for mux in mux_list():  # awaryjnie sam tsid
        if mux["tsid"] == tsid:
            return mux
    return None

def status_info():
    try:
        with urllib.request.urlopen("http://127.0.0.1/api/statusinfo", timeout=3) as r:
            return json.loads(r.read().decode("utf-8", "replace"))
    except Exception:
        return {}

def _truthy(value):
    return str(value).lower() in ("true", "1", "yes")

def in_standby(status=None):
    status = status_info() if status is None else status
    return _truthy(status.get("inStandby"))

def is_recording(status=None):
    """Czy trwa nagrywanie (statusinfo: isRecording). Streamingu do innego
    urządzenia statusinfo pewnie nie pokazuje - to znane ograniczenie."""
    status = status_info() if status is None else status
    if _truthy(status.get("isRecording")):
        return True
    return any("record" in k.lower() and _truthy(v) for k, v in status.items())

def zap(sref):
    url = "http://127.0.0.1/api/zap?sRef=" + urllib.request.quote(sref, safe=":")
    try:
        with urllib.request.urlopen(url, timeout=5) as r:
            data = json.loads(r.read().decode("utf-8", "replace"))
        return bool(data.get("result"))
    except Exception:
        return False

def mux_measurement(signal):
    """Pomiar tunera w formacie pól encji per MUX (None = brak odczytu)."""
    return {
        "snr_db": signal.get("tuner_snr_db"),
        "snr_percent": signal.get("tuner_snr_percent"),
        "agc_percent": signal.get("tuner_agc_percent"),
        "ber": signal.get("tuner_ber"),
    }

def in_scan_window(hour, start, end):
    """Czy godzina mieści się w oknie przeglądu; okno może przechodzić
    przez północ (np. 23-6), end=24 znaczy do północy, start==end = cała doba."""
    if start == end:
        return True
    if start < end:
        return start <= hour < end
    return hour >= start or hour < end

SCAN_STATE = "/tmp/decodermonitoring-muxscan.json"

def _last_scan_ts():
    try:
        with open(SCAN_STATE) as f:
            return float(json.load(f).get("last", 0))
    except Exception:
        return 0.0

def _save_scan_ts(ts):
    try:
        with open(SCAN_STATE, "w") as f:
            json.dump({"last": ts}, f)
    except OSError:
        pass

def streaming_active():
    """Czy ktoś ogląda zdalnie (stream Enigma2, port 8001).
    Aktywne połączenie TCP na porcie 8001 w /proc/net/tcp{,6}
    (stan 01 = ESTABLISHED, port lokalny 1F41 hex)."""
    for path in ("/proc/net/tcp", "/proc/net/tcp6"):
        try:
            with open(path) as f:
                lines = f.read().splitlines()[1:]
        except OSError:
            continue
        for line in lines:
            parts = line.split()
            if len(parts) < 4:
                continue
            local, state = parts[1], parts[3]
            if state == "01" and local.rsplit(":", 1)[-1].upper() == "1F41":
                return True
    return False


def night_scan(cfg, publish, now=None, sleep=time.sleep):
    """Przegląd multipleksów w czuwaniu (domyślnie cała doba co godzinę,
    pomijany podczas zdalnego oglądania - stream na porcie 8001). publish(slug, pomiar) wysyła
    pomiar jednego MUX-a. Zwraca listę zmierzonych slugów.
    Bezpieczeństwo: tylko inStandby, bez nagrywania, przerwanie od razu po
    wybudzeniu, powrót na kanał sprzed przeglądu tylko gdy nadal czuwa."""
    now = time.time() if now is None else now
    if cfg.get("mux_scan_enabled", "true") == "false":
        return []
    try:
        start = int(cfg.get("mux_scan_start_hour", "0"))
        end = int(cfg.get("mux_scan_end_hour", "0"))
        interval_min = max(5, int(cfg.get("mux_scan_interval_min", "60")))
    except ValueError:
        start, end, interval_min = 0, 0, 60
    if not in_scan_window(time.localtime(now).tm_hour, start, end):
        return []
    if now - _last_scan_ts() < interval_min * 60:
        return []
    status = status_info()
    if not in_standby(status) or is_recording(status) or streaming_active():
        return []
    muxes = mux_list()
    if not muxes:
        return []
    _save_scan_ts(now)  # od razu, żeby błąd nie zapętlił przeglądów
    original_sref = status.get("currservice_serviceref")
    measured = []
    for mux in muxes:
        status = status_info()
        if not in_standby(status) or is_recording(status) or streaming_active():
            break  # wybudzony / nagrywa / streamuje: koniec, bez powrotu zapem
        if not zap(mux["rep_sref"]):
            continue
        # Czekaj na lock, sprawdzając co sekundę, czy nikt nie wybudził.
        aborted = False
        for _ in range(6):
            sleep(1)
            if not in_standby():
                aborted = True
                break
        if aborted:
            break
        signal = tuner_signal()
        if signal.get("tuner_snr_db") is not None:
            publish(mux["slug"], mux_measurement(signal))
            measured.append(mux["slug"])
    else:
        # Pełny przegląd skończony: wróć na kanał sprzed przeglądu,
        # ale tylko jeśli dekoder nadal czuwa (nikt go nie przejął).
        if original_sref and in_standby() and not is_recording():
            zap(original_sref)
    return measured

def image_info():
    version = None
    try:
        vals = {}
        with open("/etc/image-version") as f:
            for line in f:
                if "=" in line:
                    k, v = line.rstrip("\n").split("=", 1)
                    vals[k.strip()] = v.strip()
        version = vals.get("version") or vals.get("imageversion")
        build = vals.get("build") or vals.get("imagebuild")
        if version and build and build not in version:
            version = "%s.%s" % (version, build)
    except OSError:
        pass
    slot = None
    try:
        with open("/proc/cmdline") as f:
            m = re.search(r"rootsubdir=linuxrootfs(\d+)", f.read())
        if m:
            slot = int(m.group(1))
    except OSError:
        pass
    return version, slot

UPDATE_CACHE = "/tmp/decodermonitoring-updates.json"
UPDATE_CHECK_INTERVAL = 6 * 3600  # sprawdzaj feed co 6 godzin

def updates_info():
    """Czy w feedzie OpenATV są nowsze pakiety niż zainstalowane.
    Wynik cachowany w /tmp, odświeżany co 6 h (opkg update + list-upgradable)."""
    now = time.time()
    try:
        with open(UPDATE_CACHE) as f:
            cached = json.load(f)
        if now - cached.get("checked", 0) < UPDATE_CHECK_INTERVAL:
            return {"updates_available": cached.get("count", 0) > 0,
                    "updates_count": cached.get("count", 0)}
    except (OSError, ValueError):
        cached = None
    try:
        subprocess.run(["opkg", "update"], timeout=120,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        out = subprocess.check_output(["opkg", "list-upgradable"], timeout=60,
                                      text=True)
        count = len([l for l in out.splitlines() if " - " in l])
        with open(UPDATE_CACHE, "w") as f:
            json.dump({"checked": now, "count": count}, f)
        return {"updates_available": count > 0, "updates_count": count}
    except Exception:
        if cached:
            return {"updates_available": cached.get("count", 0) > 0,
                    "updates_count": cached.get("count", 0)}
        return {"updates_available": False, "updates_count": 0}

def extra_info():
    out = {"standby": False, "current_channel": None, "current_program": None,
           "volume": None, "muted": False, "recording": False,
           "network_rx_kbps": None, "network_tx_kbps": None,
           "wifi_signal_dbm": None, "ip_address": None}
    try:
        with urllib.request.urlopen("http://127.0.0.1/api/statusinfo", timeout=3) as r:
            d = json.loads(r.read().decode("utf-8", "replace"))
        out["standby"] = str(d.get("inStandby")).lower() == "true"
        out["current_channel"] = d.get("currservice_station") or None
        out["current_program"] = d.get("currservice_name") or None
        out["volume"] = d.get("volume")
        out["muted"] = bool(d.get("muted"))
        out["recording"] = str(d.get("isRecording")).lower() == "true"
    except Exception:
        pass
    try:
        rx = tx = 0
        with open("/proc/net/dev") as f:
            for line in f:
                if ":" in line and not line.strip().startswith("lo:"):
                    p = line.split(":")[1].split()
                    rx += int(p[0]); tx += int(p[8])
        now = time.time()
        try:
            with open("/tmp/decodermonitoring-net.json") as f:
                prev = json.load(f)
            dt = now - prev["t"]
            if dt > 0:
                out["network_rx_kbps"] = round((rx - prev["rx"]) * 8 / dt / 1000, 1)
                out["network_tx_kbps"] = round((tx - prev["tx"]) * 8 / dt / 1000, 1)
        except Exception:
            pass
        with open("/tmp/decodermonitoring-net.json", "w") as f:
            json.dump({"t": now, "rx": rx, "tx": tx}, f)
    except Exception:
        pass
    try:
        with open("/proc/net/wireless") as f:
            for line in f:
                if ":" in line:
                    out["wifi_signal_dbm"] = int(float(line.split(":")[1].split()[2].rstrip(".")))
    except Exception:
        pass
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        out["ip_address"] = s.getsockname()[0]
        s.close()
    except Exception:
        pass
    if not out["ip_address"]:
        try:
            out["ip_address"] = socket.gethostbyname(socket.gethostname())
        except Exception:
            pass
    return out

def parse_ping_ms(output):
    """Czas z wyjścia ping (busybox: 'time=0.456 ms', czasem 'time<1 ms')."""
    if not output:
        return None
    m = re.search(r"time=([0-9]*\.?[0-9]+)\s*ms", output)
    if m:
        return round(float(m.group(1)), 1)
    if re.search(r"time<1\s*ms", output):
        return 0.5
    return None

def gateway_ping_ms(gw):
    """Ping do routera: prawdziwy ICMP (busybox ping), awaryjnie TCP 53/80.

    Sam TCP nie wystarcza: router może mieć oba porty zamknięte i wtedy
    pomiar znikał, mimo że sieć działała."""
    try:
        r = subprocess.run(["ping", "-c", "1", "-W", "2", gw],
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                           timeout=4)
        ms = parse_ping_ms(r.stdout.decode("utf-8", "replace"))
        if ms is not None:
            return ms
    except Exception:
        pass
    for port in (53, 80):
        try:
            start = time.time()
            s = socket.create_connection((gw, port), timeout=2)
            s.close()
            return round((time.time() - start) * 1000, 1)
        except Exception:
            continue
    return None

def extra2_info():
    out = {"tuner_frequency_mhz": None, "timers_count": None,
           "recordings_count": None, "process_count": None,
           "link_speed_mbps": None, "gateway_ping_ms": None}
    try:
        with urllib.request.urlopen("http://127.0.0.1/api/tunersignal", timeout=3) as r:
            d = json.loads(r.read().decode("utf-8", "replace"))
        freq = number(d.get("frequency"))
        out["tuner_frequency_mhz"] = round(freq / 1000, 1) if freq and freq > 10000 else freq
    except Exception:
        pass
    try:
        with urllib.request.urlopen("http://127.0.0.1/api/timerlist", timeout=3) as r:
            d = json.loads(r.read().decode("utf-8", "replace"))
        out["timers_count"] = len(d.get("timers", []))
    except Exception:
        pass
    try:
        out["recordings_count"] = len([f for f in os.listdir("/media/hdd/movie") if f.endswith(".ts")])
    except Exception:
        pass
    try:
        out["process_count"] = len([d for d in os.listdir("/proc") if d.isdigit()])
    except Exception:
        pass
    try:
        ifaces = sorted(os.listdir("/sys/class/net"))
    except Exception:
        ifaces = ["eth0", "wlan0"]
    for iface in ifaces:
        if iface == "lo":
            continue
        try:
            with open("/sys/class/net/%s/speed" % iface) as f:
                speed = int(f.read().strip())
            if speed > 0:
                out["link_speed_mbps"] = speed
                break
        except Exception:
            pass
    try:
        gw = None
        with open("/proc/net/route") as f:
            for line in f:
                p = line.split()
                if len(p) > 2 and p[1] == "00000000":
                    gw = socket.inet_ntoa(struct.pack("<L", int(p[2], 16)))
        if gw:
            out["gateway_ping_ms"] = gateway_ping_ms(gw)
    except Exception:
        pass
    return out

def collect():
    pm_cpu = hisi_pm_cpu()
    root_pct, _, _ = disk("/")
    _, hdd_free, _ = mounted_disk("/media/hdd")
    if hdd_free is None:
        # Zachowaj dotychczasowe zachowanie: brak dysku = 0.0 GB.
        _, hdd_free, _ = disk("/media/hdd")
    usb_pct, usb_free, usb_total = mounted_disk("/media/usb")
    with open("/proc/loadavg") as f:
        loads = [float(x) for x in f.read().split()[:3]]
    with open("/proc/uptime") as f:
        uptime_h = round(float(f.read().split()[0]) / 3600, 2)
    version, slot = image_info()
    data = {
        "cpu_percent": cpu_percent(),
        "cpu_temp_c": cpu_temp(pm_cpu),
        "cpu_freq_mhz": cpu_freq_mhz(pm_cpu),
        "load1": loads[0],
        "load5": loads[1] if len(loads) > 1 else None,
        "load15": loads[2] if len(loads) > 2 else None,
        "disk_root_used_percent": root_pct,
        "disk_hdd_free_gb": hdd_free,
        "usb_used_percent": usb_pct,
        "usb_total_gb": usb_total,
        "usb_free_gb": usb_free,
        "openatv_version": version,
        "image_slot": slot,
        "uptime_h": uptime_h,
    }
    data.update(meminfo())
    signal = tuner_signal()
    data.update(signal)
    data.update(updates_info())
    data.update(extra_info())
    data.update(extra2_info())
    # Analiza MUX (pasywna): który multipleks gra i jego pomiar.
    # currservice_name to tytuł programu, więc MUX rozpoznajemy
    # po currservice_serviceref i mapie transponderów z lamedb.
    status = status_info()
    mux = mux_for_sref(status.get("currservice_serviceref"))
    data["current_mux"] = mux["name"] if mux else None
    data["_mux_measurements"] = {}
    if mux and signal.get("tuner_snr_db") is not None:
        data["_mux_measurements"][mux["slug"]] = mux_measurement(signal)
    return data

def device_info():
    """Nazwa/model/producent urządzenia z informacji o dekoderze (OpenWebif
    /api/about, awaryjnie /etc/image-version), żeby u każdego był jego model."""
    brand = model = boxtype = None
    try:
        with urllib.request.urlopen("http://127.0.0.1/api/about", timeout=3) as r:
            info = json.loads(r.read().decode("utf-8", "replace")).get("info", {})
        brand = info.get("brand") or None
        model = info.get("model") or None
        boxtype = info.get("boxtype") or None
    except Exception:
        pass
    if not (brand and model):
        try:
            vals = {}
            with open("/etc/image-version") as f:
                for line in f:
                    if "=" in line:
                        k, v = line.rstrip("\n").split("=", 1)
                        vals[k.strip()] = v.strip()
            brand = brand or vals.get("machine_brand") or vals.get("brandoem")
            model = model or vals.get("machine_name")
            boxtype = boxtype or vals.get("box_type") or vals.get("machinemake")
        except OSError:
            pass
    name = " ".join(x for x in (brand, model) if x) or "Dekoder Enigma2"
    return {"identifiers": ["dekoder_octagon_sf8008"], "name": name,
            "model": model or boxtype or "Enigma2",
            "manufacturer": brand or "Enigma2",
            "sw_version": "DecoderMonitoring " + VERSION}

def discovery_payloads(cfg=None):
    allowed = mqtt_keys(cfg or read_conf())
    device = device_info()
    out = []
    for key, name, unit, dclass, icon, component, category in SENSORS:
        if key not in allowed:
            out.append(("homeassistant/%s/dekoder/%s/config" % (component, key), ""))
            continue
        payload = {
            "name": name, "unique_id": "dekoder_" + key,
            "state_topic": STATE_TOPIC,
            # Skrypt łączy się tylko na chwilę co 60 s, więc retained
            # "online" nigdy by nie zgasło po wyłączeniu dekodera.
            # expire_after: brak danych przez 300 s = encja niedostępna w HA.
            "expire_after": 300,
            "icon": icon, "device": device,
        }
        if component == "binary_sensor":
            payload["value_template"] = "{{ 'ON' if value_json.%s else 'OFF' }}" % key
            payload["payload_on"] = "ON"
            payload["payload_off"] = "OFF"
        else:
            payload["value_template"] = "{{ value_json.%s }}" % key
        if category:
            payload["entity_category"] = category
        if unit:
            payload["unit_of_measurement"] = unit
        if dclass:
            payload["device_class"] = dclass
        if component == "sensor" and key not in TEXT_KEYS and key != "image_slot":
            payload["state_class"] = "measurement"
        out.append(("homeassistant/%s/dekoder/%s/config" % (component, key),
                    json.dumps(payload)))
    # Encje per MUX: osobny topic stanu na multipleks, aktualizowany tylko
    # gdy ten MUX gra (pasywnie) albo podczas nocnego przeglądu.
    # expire_after długi (doba), żeby wykres nie wpadał w unavailable
    # między pomiarami danego multipleksu.
    for mux in mux_list():
        for field, suffix, unit, dclass, icon, category in MUX_FIELDS:
            key = "%s_%s" % (mux["slug"], field)
            topic = "homeassistant/sensor/dekoder/%s/config" % key
            if key not in allowed:
                out.append((topic, ""))
                continue
            payload = {
                "name": "%s %s" % (mux["name"], suffix),
                "unique_id": "dekoder_" + key,
                "state_topic": MUX_STATE_TOPIC % mux["slug"],
                "value_template": "{{ value_json.%s }}" % field,
                "expire_after": 86400,
                "icon": icon, "device": device,
                "state_class": "measurement",
            }
            if category:
                payload["entity_category"] = category
            if unit:
                payload["unit_of_measurement"] = unit
            if dclass:
                payload["device_class"] = dclass
            out.append((topic, json.dumps(payload)))
    return out

def mux_state_messages(measurements, cfg):
    """Wiadomości MQTT z pomiarami per MUX (tylko włączone pola)."""
    allowed = enabled_keys(cfg)
    msgs = []
    for slug, measurement in measurements.items():
        body = {field: measurement.get(field) for field, *_ in MUX_FIELDS
                if "%s_%s" % (slug, field) in allowed}
        if body:
            msgs.append((MUX_STATE_TOPIC % slug, json.dumps(body), False))
    return msgs

# --- minimalny klient MQTT 3.1.1 (QoS 0) ---
def _enc_len(n):
    out = b""
    while True:
        b = n % 128; n //= 128
        out += bytes([b | (0x80 if n else 0)])
        if not n:
            return out

def _enc_str(s):
    b = s.encode()
    return struct.pack("!H", len(b)) + b

def mqtt_publish(cfg, messages):
    """messages: lista (topic, payload_str, retain). Jedno połączenie."""
    flags = 0x02  # clean session
    payload = _enc_str(cfg["client_id"])
    if cfg.get("username"):
        flags |= 0x80; payload += _enc_str(cfg["username"])
        if cfg.get("password"):
            flags |= 0x40; payload += _enc_str(cfg["password"])
    var = _enc_str("MQTT") + bytes([4, flags]) + struct.pack("!H", 60)
    connect = bytes([0x10]) + _enc_len(len(var) + len(payload)) + var + payload
    with socket.create_connection((cfg["host"], int(cfg["port"])), timeout=10) as s:
        s.sendall(connect)
        resp = s.recv(4)
        if len(resp) < 4 or resp[0] != 0x20 or resp[3] != 0:
            raise IOError("MQTT CONNACK odrzucony: %r" % resp)
        for topic, body, retain in messages:
            var = _enc_str(topic); data = body.encode()
            s.sendall(bytes([0x30 | (1 if retain else 0)]) +
                      _enc_len(len(var) + len(data)) + var + data)
        s.sendall(b"\xe0\x00")

# --- Serwer statusu HTTP dla integracji HACS (tylko odczyt, sieć lokalna) ---
_status_cache = {"device": {}, "sensors": {}}
_status_lock = threading.Lock()

def _update_status_cache(data):
    with _status_lock:
        _status_cache["device"] = device_info()
        _status_cache["sensors"] = data


# --- Autowykrywanie w sieci (zeroconf) ---
def write_avahi_service(port):
    """Ogłasza dekoder w sieci (zeroconf) dla autowykrywania w HA."""
    folder = "/etc/avahi/services"
    if not os.path.isdir(folder):
        return
    xml = """<?xml version="1.0" standalone='no'?>
<!DOCTYPE service-group SYSTEM "avahi-service.dtd">
<service-group>
  <name replace-wildcards="yes">DecoderMonitoring (%h)</name>
  <service>
    <type>_decodermonitoring._tcp</type>
    <port>__PORT__</port>
    <txt-record>path=/status.json</txt-record>
  </service>
</service-group>
""".replace("__PORT__", str(port))
    try:
        with open(os.path.join(folder, "decodermonitoring.service"), "w") as f:
            f.write(xml)
    except OSError:
        pass


class _StatusHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path.split("?")[0] != "/status.json":
            self.send_response(404); self.end_headers(); return
        with _status_lock:
            body = json.dumps(_status_cache, ensure_ascii=False).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)
    def log_message(self, *args):
        pass

def start_http_server(cfg):
    if cfg.get("http_enabled", "true") == "false":
        return None
    try:
        port = int(cfg.get("http_port", "8088"))
    except ValueError:
        port = 8088
    try:
        server = ThreadingHTTPServer(("0.0.0.0", port), _StatusHandler)
    except OSError as e:
        print("decodermonitoring http:", e, file=sys.stderr)
        return None
    threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        write_avahi_service(port)
    except Exception as e:
        print("decodermonitoring avahi:", e, file=sys.stderr)
    return server


def main():
    cfg = read_conf()
    if cfg.get("enabled","true") == "false" and "--dry-run" not in sys.argv:
        return
    if "--dry-run" in sys.argv:
        print(json.dumps(collect(), indent=2, ensure_ascii=False))
        for topic, payload in discovery_payloads():
            print(topic, payload)
        return
    start_http_server(cfg)
    first = True
    while True:
        cfg = read_conf()  # synchronizacja z plikiem conf przy kazdym cyklu
        if cfg.get("enabled", "true") == "false":
            time.sleep(15)
            continue
        try:
            interval = max(15, int(cfg.get("interval", "60")))
        except ValueError:
            interval = 60
        try:
            msgs = []
            if True:
                msgs += [(t, p, True) for t, p in discovery_payloads(cfg)]
                first = False
            collected = collect()
            measurements = collected.pop("_mux_measurements", {})
            _update_status_cache(
                {k: v for k, v in collected.items() if k in http_keys(cfg)})
            data = {k: v for k, v in collected.items() if k in mqtt_keys(cfg)}
            if cfg.get("host"):
                msgs.append((STATE_TOPIC, json.dumps(data), False))
                msgs += mux_state_messages(measurements, cfg)
                mqtt_publish(cfg, msgs)
            # Nocny przegląd multipleksów (tylko w czuwaniu, w oknie godzin).
            def _publish_mux(slug, measurement):
                scan_msgs = [(t, p, True) for t, p in discovery_payloads(cfg)]
                scan_msgs += mux_state_messages({slug: measurement}, cfg)
                if scan_msgs:
                    mqtt_publish(cfg, scan_msgs)
            night_scan(cfg, _publish_mux)
        except Exception as e:  # nie wywalaj się na błędzie sieci
            print("decodermonitoring:", e, file=sys.stderr)
            first = True
        if "--once" in sys.argv:
            break
        time.sleep(interval)

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Lekki monitor Octagona: /proc + OpenWebif -> MQTT (HA discovery) -> HA -> Influx -> Grafana.
Bez zależności: czysty socket, MQTT 3.1.1 QoS 0. Konfiguracja: /etc/decodermonitoring.conf
(format klucz=wartosc, prawa 600). Tryb testowy: --dry-run wypisuje JSON i discovery.
"""
import json, os, re, socket, struct, subprocess, sys, time, urllib.request

CONF = os.environ.get("DEKODER_MONITOR_CONF", "/etc/decodermonitoring.conf")
STATE_TOPIC = "dekoder/system/state"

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
TEXT_KEYS = {"openatv_version","current_channel","current_program","ip_address"}
DEFAULT_ON = {key for key, *_ in SENSORS} - {'network_tx_kbps', 'ip_address', 'current_channel', 'current_program', 'volume', 'timers_count', 'recording', 'wifi_signal_dbm', 'muted', 'network_rx_kbps', 'tuner_frequency_mhz', 'standby', 'process_count', 'recordings_count', 'link_speed_mbps', 'gateway_ping_ms'}
CATEGORIES = {'cat_system': ['cpu_percent', 'cpu_temp_c', 'cpu_freq_mhz', 'ram_used_percent', 'ram_available_mb', 'swap_used_percent', 'swap_used_mb', 'swap_total_mb', 'load1', 'load5', 'load15', 'openatv_version', 'image_slot', 'uptime_h', 'process_count'], 'cat_dvbt2': ['tuner_snr_percent', 'tuner_snr_db', 'tuner_agc_percent', 'tuner_ber', 'tuner_lock', 'tuner_frequency_mhz'], 'cat_disks': ['disk_root_used_percent', 'disk_hdd_free_gb', 'usb_used_percent', 'usb_total_gb', 'usb_free_gb', 'recordings_count'], 'cat_updates': ['updates_available', 'updates_count'], 'cat_network': ['network_rx_kbps', 'network_tx_kbps', 'wifi_signal_dbm', 'ip_address', 'link_speed_mbps', 'gateway_ping_ms'], 'cat_tv': ['standby', 'current_channel', 'current_program', 'volume', 'muted', 'recording', 'timers_count']}
def enabled_keys(cfg):
    keys=set()
    disabled_cats = {c for c in CATEGORIES if cfg.get(c, "true") == "false"}
    cat_of = {k: c for c, ks in CATEGORIES.items() for k in ks}
    for key,*_ in SENSORS:
        if cat_of.get(key) in disabled_cats:
            continue
        default = "true" if key in DEFAULT_ON else "false"
        if cfg.get("send_"+key, default) != "false":
            keys.add(key)
    return keys


def read_conf():
    cfg = {"host": "192.168.1.10", "port": "1883", "username": "", "password": "",
           "client_id": "decodermonitoring", "interval": "60"}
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
    t1, i1 = snap(); time.sleep(sample); t2, i2 = snap()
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
    return out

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
    for iface in ("eth0", "wlan0"):
        try:
            with open("/sys/class/net/%s/speed" % iface) as f:
                out["link_speed_mbps"] = int(f.read().strip())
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
            start = time.time()
            s = socket.create_connection((gw, 53), timeout=2)
            s.close()
            out["gateway_ping_ms"] = round((time.time() - start) * 1000, 1)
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
    data.update(tuner_signal())
    data.update(updates_info())
    data.update(extra_info())
    data.update(extra2_info())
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
            "manufacturer": brand or "Enigma2"}

def discovery_payloads(cfg=None):
    allowed = enabled_keys(cfg or read_conf())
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
    return out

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

def main():
    cfg = read_conf()
    if cfg.get("enabled","true") == "false" and "--dry-run" not in sys.argv:
        return
    if "--dry-run" in sys.argv:
        print(json.dumps(collect(), indent=2, ensure_ascii=False))
        for topic, payload in discovery_payloads():
            print(topic, payload)
        return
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
            data = {k: v for k, v in collect().items() if k in enabled_keys(cfg)}
            msgs.append((STATE_TOPIC, json.dumps(data), False))
            mqtt_publish(cfg, msgs)
        except Exception as e:  # nie wywalaj się na błędzie sieci
            print("decodermonitoring:", e, file=sys.stderr)
            first = True
        if "--once" in sys.argv:
            break
        time.sleep(interval)

if __name__ == "__main__":
    main()

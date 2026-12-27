#!/usr/bin/env python3
"""Lekki monitor Octagona: /proc + /sys -> MQTT (HA discovery) -> HA -> Influx -> Grafana.
Bez zależności: czysty socket, MQTT 3.1.1 QoS 0. Konfiguracja: /etc/decodermonitoring.conf
(format klucz=wartosc, prawa 600). Tryb testowy: --dry-run wypisuje JSON i discovery.
"""
import json, os, re, socket, struct, sys, time

CONF = os.environ.get("DEKODER_MONITOR_CONF", "/etc/decodermonitoring.conf")
STATE_TOPIC = "dekoder/system/state"
AVAIL_TOPIC = "dekoder/system/availability"

SENSORS = [
    # klucz, nazwa PL, jednostka, device_class, ikona
    ("cpu_percent", "Dekoder CPU", "%", None, "mdi:cpu-64-bit"),
    ("cpu_temp_c", "Dekoder temperatura CPU", "°C", "temperature", "mdi:thermometer"),
    ("ram_used_percent", "Dekoder RAM", "%", None, "mdi:memory"),
    ("ram_available_mb", "Dekoder RAM wolny", "MB", None, "mdi:memory"),
    ("load1", "Dekoder load 1m", None, None, "mdi:gauge"),
    ("disk_root_used_percent", "Dekoder dysk root", "%", None, "mdi:harddisk"),
    ("disk_hdd_free_gb", "Dekoder wolne /media/hdd", "GB", None, "mdi:harddisk"),
    ("uptime_h", "Dekoder uptime", "h", "duration", "mdi:timer-outline"),
]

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
    return used_pct, round(avail / 1024)

def cpu_temp():
    # Octagon SF8008 / HiSilicon: "Tsensor: temperature = 49 degree"
    try:
        with open("/proc/hisi/msp/pm_cpu") as f:
            m = re.search(r"Tsensor:\s*temperature\s*=\s*(\d+(?:\.\d+)?)", f.read())
        if m:
            c = float(m.group(1))
            if 0 < c < 150:
                return round(c, 1)
    except OSError:
        pass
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

def disk(path):
    try:
        s = os.statvfs(path)
    except OSError:
        return None, None
    total = s.f_blocks * s.f_frsize
    free = s.f_bavail * s.f_frsize
    used_pct = round(100.0 * (total - free) / total, 1) if total else None
    return used_pct, round(free / 1e9, 2)

def collect():
    ram_pct, ram_avail = meminfo()
    root_pct, _ = disk("/")
    _, hdd_free = disk("/media/hdd")
    with open("/proc/loadavg") as f:
        load1 = float(f.read().split()[0])
    with open("/proc/uptime") as f:
        uptime_h = round(float(f.read().split()[0]) / 3600, 2)
    return {
        "cpu_percent": cpu_percent(),
        "cpu_temp_c": cpu_temp(),
        "ram_used_percent": ram_pct,
        "ram_available_mb": ram_avail,
        "load1": load1,
        "disk_root_used_percent": root_pct,
        "disk_hdd_free_gb": hdd_free,
        "uptime_h": uptime_h,
    }

def discovery_payloads():
    device = {"identifiers": ["dekoder_octagon_sf8008"], "name": "Dekoder Octagon",
              "model": "SF8008 V3 Supreme Combo", "manufacturer": "Octagon"}
    out = []
    for key, name, unit, dclass, icon in SENSORS:
        payload = {
            "name": name, "unique_id": "dekoder_" + key,
            "state_topic": STATE_TOPIC,
            # Skrypt łączy się tylko na chwilę co 60 s, więc retained
            # "online" nigdy by nie zgasło po wyłączeniu dekodera.
            # expire_after: brak danych przez 180 s = encja niedostępna w HA.
            "expire_after": 180,
            "value_template": "{{ value_json.%s }}" % key,
            "icon": icon, "device": device,
        }
        if unit:
            payload["unit_of_measurement"] = unit
        if dclass:
            payload["device_class"] = dclass
            payload["state_class"] = "measurement"
        elif key != "uptime_h":
            payload["state_class"] = "measurement"
        out.append(("homeassistant/sensor/dekoder/%s/config" % key, json.dumps(payload)))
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
    if "--dry-run" in sys.argv:
        print(json.dumps(collect(), indent=2, ensure_ascii=False))
        for topic, payload in discovery_payloads():
            print(topic, payload)
        return
    interval = max(15, int(cfg.get("interval", "60")))
    first = True
    while True:
        try:
            msgs = []
            if first:
                msgs += [(t, p, True) for t, p in discovery_payloads()]
                first = False
            msgs.append((STATE_TOPIC, json.dumps(collect()), False))
            mqtt_publish(cfg, msgs)
        except Exception as e:  # nie wywalaj się na błędzie sieci
            print("decodermonitoring:", e, file=sys.stderr)
            first = True
        if "--once" in sys.argv:
            break
        time.sleep(interval)

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""DecoderControl: sterowanie dekoderem Enigma2 z Home Assistant.

Osobna wtyczka od DecoderMonitoring (monitoring): przyciski restart GUI,
restart dekodera, przełączenie slotu oraz informacja o bieżącym kanale
dla kamery w HA. Tylko POST /control, sieć lokalna.
Konfiguracja: /etc/decodercontrol.conf (klucz=wartosc, prawa 600).
"""
import json, os, re, subprocess, sys, threading, time, urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs

CONF = os.environ.get("DECODERCONTROL_CONF", "/etc/decodercontrol.conf")
CONTROL_ACTIONS = ("restart_gui", "reboot", "switch_slot")


def read_conf():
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


def available_slots():
    slots = []
    if os.path.isdir("/boot"):
        for name in sorted(os.listdir("/boot")):
            if name.startswith("STARTUP_") and name[8:].isdigit():
                slots.append(int(name[8:]))
    return slots


_SLOT_CACHE = {"time": 0, "data": None}

def _parse_image_version(text):
    vals = {}
    for line in text.splitlines():
        if "=" in line:
            k, v = line.split("=", 1)
            vals[k.strip()] = v.strip()
    version = vals.get("version") or vals.get("imageversion") or vals.get("imgversion")
    build = vals.get("build") or vals.get("imagebuild") or vals.get("imgrevision")
    if version and build and build not in version:
        version = "%s.%s" % (version, build)
    distro = vals.get("distro") or vals.get("displaydistro") or vals.get("imagename")
    return distro, version

def _slot_label(slot, distro, version):
    beta = bool(version and "beta" in version.lower())
    name = {"openatv": "OpenATV"}.get((distro or "").lower(), distro or "OpenATV")
    if version:
        clean = re.sub(r"~?beta.*$", "", version, flags=re.I)
        clean = re.sub(r"\.\d{8}$", "", clean).strip(" .~-")
        label = "Slot %d — %s %s (%s)" % (slot, name, clean, "beta" if beta else "stabilny")
    else:
        label = "Slot %d" % slot
    return {"slot": slot, "distro": distro, "version": version,
            "beta": beta, "label": label}

def _slots_from_multiboot_json():
    try:
        with open("/var/run/multiboot.json") as f:
            data = json.load(f)
    except (OSError, ValueError):
        return None
    slots = data.get("slots") or {}
    out = []
    items = slots.items() if isinstance(slots, dict) else enumerate(slots, 1)
    for key, info in items:
        try:
            slot = int(key)
        except (TypeError, ValueError):
            continue
        if not isinstance(info, dict):
            continue
        if (info.get("status") or "").lower() == "empty":
            out.append({"slot": slot, "distro": None, "version": None,
                        "beta": False, "label": "Slot %d — pusty" % slot})
            continue
        version = info.get("imgversion") or info.get("version")
        build = info.get("imgrevision") or info.get("compiledate")
        if version and build and str(build) not in str(version):
            version = "%s.%s" % (version, build)
        out.append(_slot_label(slot, info.get("displaydistro") or info.get("imagename"),
                               str(version) if version else None))
    return sorted(out, key=lambda x: x["slot"]) or None

def _parse_startup(cmdline):
    def grab(key):
        m = re.search(key + r"=([^\s'\"]+)", cmdline or "")
        return m.group(1) if m else None
    return grab("root"), grab("rootsubdir") or ""

def _mounted_path(device):
    """Punkt montowania urządzenia z /proc/mounts (najkrótszy, bez /)."""
    best = None
    try:
        with open("/proc/mounts") as f:
            for line in f:
                parts = line.split()
                if len(parts) >= 2 and parts[0] == device and parts[1] != "/":
                    if best is None or len(parts[1]) < len(best):
                        best = parts[1]
    except OSError:
        pass
    return best

def _read_slot_version(root, subdir):
    """Wersja obrazu slotu z <rootsubdir>/etc/image-version na partycji root.

    Wszystkie sloty SF8008 to podkatalogi linuxrootfsN na jednej partycji
    userdata, która jest już zamontowana jako / bieżącego slotu — ponowny
    mount tej samej partycji read-only potrafi się nie udać, więc najpierw
    szukamy istniejącego punktu montowania, potem montujemy z -t ext4
    i opcją noload (bez odtwarzania dziennika na partycji rw).
    """
    rel = os.path.join(subdir, "etc", "image-version") if subdir else os.path.join("etc", "image-version")
    existing = _mounted_path(root)
    if existing:
        try:
            with open(os.path.join(existing, rel)) as f:
                return _parse_image_version(f.read())
        except OSError:
            pass
    mnt = "/tmp/.decodercontrol-mnt"
    mounted = False
    try:
        os.makedirs(mnt, exist_ok=True)
        for args in (["mount", "-t", "ext4", "-o", "ro,noload", root, mnt],
                     ["mount", "-o", "ro", root, mnt],
                     ["mount", root, mnt]):
            r = subprocess.run(args, timeout=10, capture_output=True)
            if r.returncode == 0:
                mounted = True
                break
        if not mounted:
            return None, None
        with open(os.path.join(mnt, rel)) as f:
            return _parse_image_version(f.read())
    except Exception:
        return None, None
    finally:
        if mounted:
            subprocess.run(["umount", mnt], timeout=10, capture_output=True)

def _current_slot():
    try:
        with open("/proc/cmdline") as f:
            m = re.search(r"rootsubdir=linuxrootfs(\d+)", f.read())
        return int(m.group(1)) if m else None
    except OSError:
        return None

def _slots_from_mounts():
    out = []
    current = _current_slot()
    for slot in available_slots():
        distro = version = None
        try:
            with open("/boot/STARTUP_%d" % slot) as f:
                cmdline = f.read()
        except OSError:
            cmdline = ""
        root, subdir = _parse_startup(cmdline)
        if slot == current:
            try:
                with open("/etc/image-version") as f:
                    distro, version = _parse_image_version(f.read())
            except OSError:
                pass
        if not version and root and root.startswith("/dev/"):
            distro, version = _read_slot_version(root, subdir)
        out.append(_slot_label(slot, distro, version))
    return out

def slot_info():
    now = time.time()
    if _SLOT_CACHE["data"] is not None and now - _SLOT_CACHE["time"] < 300:
        return _SLOT_CACHE["data"]
    data = _slots_from_multiboot_json() or _slots_from_mounts()
    _SLOT_CACHE.update(time=now, data=data)
    return data


def current_stream():
    try:
        with urllib.request.urlopen("http://127.0.0.1/api/statusinfo", timeout=3) as r:
            d = json.loads(r.read().decode("utf-8", "replace"))
        return {"service_ref": d.get("currservice_serviceref"),
                "channel": d.get("currservice_station")}
    except Exception:
        return {"service_ref": None, "channel": None}


def run_control(action, slot=None):
    if action == "restart_gui":
        subprocess.Popen(["sh", "-c", "init 4; sleep 3; init 3"])
        return True, "restart GUI"
    if action == "reboot":
        subprocess.Popen(["sh", "-c", "sleep 1; reboot"])
        return True, "restart dekodera"
    if action == "switch_slot":
        if slot not in available_slots():
            return False, "brak slotu %s" % slot
        with open("/boot/STARTUP_%d" % slot, "rb") as f:
            content = f.read()
        with open("/boot/STARTUP", "wb") as f:
            f.write(content)
        os.sync()
        subprocess.Popen(["sh", "-c", "sleep 1; reboot"])
        return True, "przełączenie na slot %d i restart" % slot
    return False, "nieznana akcja"


def write_avahi_service(port):
    folder = "/etc/avahi/services"
    if not os.path.isdir(folder):
        return
    xml = """<?xml version="1.0" standalone='no'?>
<!DOCTYPE service-group SYSTEM "avahi-service.dtd">
<service-group>
  <name replace-wildcards="yes">DecoderControl (%h)</name>
  <service>
    <type>_decodercontrol._tcp</type>
    <port>__PORT__</port>
    <txt-record>path=/status.json</txt-record>
  </service>
</service-group>
""".replace("__PORT__", str(port))
    try:
        with open(os.path.join(folder, "decodercontrol.service"), "w") as f:
            f.write(xml)
    except OSError:
        pass


class Handler(BaseHTTPRequestHandler):
    def _json(self, code, obj):
        body = json.dumps(obj, ensure_ascii=False).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if urlparse(self.path).path != "/status.json":
            self.send_response(404); self.end_headers(); return
        mode = read_conf().get("stream_mode", "full")
        self._json(200, {"slots": available_slots(), "slot_info": slot_info(), "stream": current_stream(),
                         "stream_mode": mode,
                         "stream_port": 8002 if mode == "transcoded" else 8001})

    def do_POST(self):
        parsed = urlparse(self.path)
        if parsed.path != "/control":
            self.send_response(404); self.end_headers(); return
        params = parse_qs(parsed.query)
        action = (params.get("action") or [""])[0]
        slot_raw = (params.get("slot") or [None])[0]
        slot = int(slot_raw) if slot_raw and slot_raw.isdigit() else None
        if action not in CONTROL_ACTIONS:
            self._json(400, {"ok": False, "error": "nieznana akcja"})
            return
        ok, message = run_control(action, slot)
        self._json(200 if ok else 400, {"ok": ok, "message": message})

    def log_message(self, *args):
        pass


def main():
    cfg = read_conf()
    if cfg.get("enabled", "true") == "false":
        return
    try:
        port = int(cfg.get("port", "8089"))
    except ValueError:
        port = 8089
    server = ThreadingHTTPServer(("0.0.0.0", port), Handler)
    try:
        write_avahi_service(port)
    except Exception:
        pass
    server.serve_forever()


if __name__ == "__main__":
    main()

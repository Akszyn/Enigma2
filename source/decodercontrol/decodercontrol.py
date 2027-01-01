#!/usr/bin/env python3
"""DecoderControl: sterowanie dekoderem Enigma2 z Home Assistant.

Osobna wtyczka od DecoderMonitoring (monitoring): przyciski restart GUI,
restart dekodera, przełączenie slotu oraz informacja o bieżącym kanale
dla kamery w HA. Tylko POST /control, sieć lokalna.
Konfiguracja: /etc/decodercontrol.conf (klucz=wartosc, prawa 600).
"""
import json, os, subprocess, sys, threading, time, urllib.request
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
        self._json(200, {"slots": available_slots(), "stream": current_stream(),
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

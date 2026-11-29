"""Fake WThermostat HTTP API for testing ui/index.html on the PC.

Mimics: GET/PUT /things/thermostat/properties[/<name>], GET /things/thermostat/schedules,
GET /save_thermostat_schedules?w1h=..&w1t=.. ; serves ui/index.html on "/".
Usage: python tools/mock_thermostat.py [port]
"""
import json
import os
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

HERE = os.path.dirname(os.path.abspath(__file__))
UI = os.path.join(HERE, "..", "ui", "index.html")

# demo values
STATE = {"idx": "Living room", "ip": "127.0.0.1", "firmware": "1.23-ui (mock)",
         "switchBackToAuto": False, "temperature": 17.5, "targetTemperature": 15.0,
         "deviceOn": True, "schedulesMode": "auto", "ecoMode": False, "locked": False,
         "mode": "auto", "preset": "none", "action": "idle", "state": "off",
         "mcuId": "mock1.0.0"}
TIMES = ["06:00", "08:00", "11:30", "13:30", "17:00", "22:00"]
SCHED = {}
for d in "wau":
    for i, t in enumerate(TIMES, 1):
        SCHED[f"{d}{i}h"] = t
        SCHED[f"{d}{i}t"] = (20.5, 17.0, 17.0, 17.0, 21.0, 16.0)[i - 1] if d == "w" else (21.0, 21.0, 21.0, 20.0, 21.0, 16.0)[i - 1]
LOG = []


def recompute():
    if not STATE["deviceOn"]:
        STATE["action"], STATE["state"] = "off", "off"
    else:
        heating = STATE["temperature"] < STATE["targetTemperature"]
        STATE["action"] = "heating" if heating else "idle"
        STATE["state"] = "heating" if heating else "off"
    STATE["schedulesMode"] = "auto" if STATE["mode"] == "auto" else "off"


class H(BaseHTTPRequestHandler):
    def _send(self, code, body, ctype="application/json"):
        data = body if isinstance(body, bytes) else body.encode()
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, fmt, *args):
        pass

    def do_GET(self):
        u = urlparse(self.path)
        p = u.path.rstrip("/") or "/"
        if p == "/":
            with open(UI, encoding="utf-8") as f:
                html = f.read()
            if LANG != "it":
                from make_ui_header import translate
                html = translate(html, LANG)
            return self._send(200, html.encode("utf-8"), "text/html; charset=utf-8")
        if p == "/things/thermostat/properties":
            recompute()
            return self._send(200, json.dumps(STATE))
        if p == "/things/thermostat/schedules":
            return self._send(200, json.dumps(SCHED))
        if p == "/save_thermostat_schedules":
            q = parse_qs(u.query)
            for k, v in q.items():
                if k in SCHED:
                    SCHED[k] = float(v[0]) if k.endswith("t") else v[0]
            LOG.append(("schedules", dict(q)))
            print("SAVE schedules", {k: v[0] for k, v in q.items()}, flush=True)
            return self._send(200, "<html>Schedules have been saved</html>", "text/html")
        if p == "/_log":
            return self._send(200, json.dumps(LOG))
        return self._send(404, "404: Not found", "text/plain")

    def do_PUT(self):
        p = urlparse(self.path).path.rstrip("/")
        if not p.startswith("/things/thermostat/properties"):
            return self._send(404, "")
        body = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
        for k, v in body.items():
            if k in STATE and k not in ("temperature", "action", "state", "mcuId"):
                STATE[k] = v
        recompute()
        LOG.append(("put", body))
        print("PUT", body, flush=True)
        return self._send(200, json.dumps({k: STATE[k] for k in body if k in STATE}))


LANG = "it"

if __name__ == "__main__":
    sys.path.insert(0, HERE)
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8099
    LANG = sys.argv[2] if len(sys.argv) > 2 else "it"
    print(f"Mock thermostat on http://127.0.0.1:{port}", flush=True)
    ThreadingHTTPServer(("127.0.0.1", port), H).serve_forever()

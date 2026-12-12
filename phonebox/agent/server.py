#!/usr/bin/env python3
"""PhoneDeck local companion agent. Read-only system metrics; no remote shell."""
from __future__ import annotations
import json
import os
import platform
import secrets
import shutil
import socket
import time
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Lock

try:
    import psutil
except ImportError:
    psutil = None

WEB_ROOT = Path(__file__).resolve().parents[1]
HOST = "0.0.0.0"
PORT = int(os.environ.get("PHONEDECK_PORT", "8765"))
PAIR_CODE = f"{secrets.randbelow(1_000_000):06d}"
TOKEN = secrets.token_urlsafe(32)
PAIR_LOCK = Lock()
PAIR_ATTEMPTS: dict[str, list[float]] = {}
CPU_PREV = None
CPU_LOCK = Lock()


def linux_cpu_percent():
    global CPU_PREV
    try:
        values = [int(x) for x in Path("/proc/stat").read_text().splitlines()[0].split()[1:]]
        idle = values[3] + (values[4] if len(values) > 4 else 0)
        total = sum(values)
        with CPU_LOCK:
            old = CPU_PREV
            CPU_PREV = (idle, total)
        if old is None:
            return 0.0
        delta_total = total - old[1]
        delta_idle = idle - old[0]
        return round(max(0, min(100, 100 * (delta_total - delta_idle) / max(1, delta_total))), 1)
    except (OSError, ValueError, IndexError):
        return 0.0


def linux_memory():
    values = {}
    try:
        for line in Path("/proc/meminfo").read_text().splitlines():
            key, raw = line.split(":", 1)
            values[key] = int(raw.strip().split()[0]) * 1024
        total = values.get("MemTotal", 0)
        available = values.get("MemAvailable", values.get("MemFree", 0))
        used = max(0, total - available)
        return total, used
    except (OSError, ValueError, IndexError):
        return 0, 0


def linux_network():
    result = []
    try:
        for line in Path("/proc/net/dev").read_text().splitlines()[2:]:
            name, raw = line.split(":", 1)
            name = name.strip()
            if name == "lo":
                continue
            fields = [int(v) for v in raw.split()]
            if len(fields) >= 9:
                result.append({"name": name, "rx_bytes": fields[0], "tx_bytes": fields[8]})
    except (OSError, ValueError, IndexError):
        pass
    return result


def get_stats():
    if psutil:
        cpu = psutil.cpu_percent(interval=0.15)
        vm = psutil.virtual_memory()
        total, used = vm.total, vm.used
        uptime = int(time.time() - psutil.boot_time())
        disks = []
        for part in psutil.disk_partitions(all=False):
            if not part.mountpoint or part.fstype in ("squashfs", "tmpfs", "devtmpfs"):
                continue
            try:
                d = psutil.disk_usage(part.mountpoint)
                disks.append({"name": part.mountpoint, "used_percent": d.percent,
                              "used_gb": round(d.used / 1024**3, 2),
                              "total_gb": round(d.total / 1024**3, 2)})
            except (PermissionError, OSError):
                continue
        net = psutil.net_io_counters(pernic=True)
        network = [{"name": name, "rx_bytes": item.bytes_recv, "tx_bytes": item.bytes_sent}
                   for name, item in net.items() if name != "lo" and (item.bytes_recv or item.bytes_sent)]
        cores = psutil.cpu_count(logical=True) or 1
    else:
        cpu = linux_cpu_percent()
        total, used = linux_memory()
        try:
            uptime = int(float(Path("/proc/uptime").read_text().split()[0]))
        except (OSError, ValueError, IndexError):
            uptime = 0
        d = shutil.disk_usage("/")
        disks = [{"name": "/", "used_percent": round(d.used / max(1, d.total) * 100, 1),
                  "used_gb": round(d.used / 1024**3, 2), "total_gb": round(d.total / 1024**3, 2)}]
        network = linux_network()
        cores = os.cpu_count() or 1

    total_gb = total / 1024**3
    used_gb = used / 1024**3
    return {
        "cpu": round(float(cpu), 1), "cpu_cores": cores,
        "ram": round(used / max(1, total) * 100, 1),
        "ram_used": round(used_gb, 2), "ram_total": round(total_gb, 2),
        "hostname": socket.gethostname(),
        "os": f"{platform.system()} {platform.release()}",
        "uptime": uptime, "disk": disks[:8], "network": network[:12],
        "timestamp": int(time.time())
    }


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(WEB_ROOT), **kwargs)

    def end_headers(self):
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def send_json(self, status, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def read_json(self):
        length = min(int(self.headers.get("Content-Length", "0")), 4096)
        return json.loads(self.rfile.read(length) or b"{}")

    def do_POST(self):
        if self.path != "/api/pair":
            return self.send_json(404, {"error": "Endpoint bulunamadı."})
        ip = self.client_address[0]
        now = time.time()
        attempts = [t for t in PAIR_ATTEMPTS.get(ip, []) if now - t < 60]
        if len(attempts) >= 8:
            PAIR_ATTEMPTS[ip] = attempts
            return self.send_json(429, {"error": "Çok fazla deneme. Bir dakika bekle."})
        attempts.append(now)
        PAIR_ATTEMPTS[ip] = attempts
        try:
            code = str(self.read_json().get("code", ""))
        except (ValueError, TypeError):
            return self.send_json(400, {"error": "Geçersiz istek."})
        if not secrets.compare_digest(code, PAIR_CODE):
            return self.send_json(401, {"error": "Eşleştirme kodu hatalı."})
        with PAIR_LOCK:
            return self.send_json(200, {"token": TOKEN})

    def do_GET(self):
        if self.path.split("?", 1)[0] == "/api/health":
            return self.send_json(200, {"ok": True, "name": "PhoneDeck Agent"})
        if self.path.split("?", 1)[0] == "/api/stats":
            supplied = self.headers.get("X-PhoneDeck-Token", "")
            if not secrets.compare_digest(supplied, TOKEN):
                return self.send_json(401, {"error": "Eşleştirme gerekli."})
            return self.send_json(200, get_stats())
        return super().do_GET()

    def log_message(self, fmt, *args):
        # Keep access logs minimal; do not print pairing tokens.
        if self.path.startswith("/api/"):
            print(f"[api] {self.client_address[0]} {self.command} {self.path.split('?')[0]}")


def get_lan_ip():
    probe = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        # UDP connect selects the outbound interface without sending a packet.
        probe.connect(("192.0.2.1", 80))
        return probe.getsockname()[0]
    except OSError:
        return "127.0.0.1"
    finally:
        probe.close()


if __name__ == "__main__":
    server = ThreadingHTTPServer((HOST, PORT), Handler)
    print("\nPhoneDeck Agent hazır.")
    print(f"Bu bilgisayarda: http://127.0.0.1:{PORT}/")
    print(f"Yerel ağ adresi: http://{get_lan_ip()}:{PORT}/")
    print(f"Eşleştirme kodu: {PAIR_CODE}")
    print("Telefon ve bilgisayar aynı Wi-Fi ağında olmalı.")
    print("Güvenlik: Bu portu internete açma; yönlendiricide port yönlendirme yapma.\n")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nPhoneDeck Agent kapatılıyor.")
    finally:
        server.server_close()

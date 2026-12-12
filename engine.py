import numpy as np
import scipy.signal as signal
import time
import json
import http.server
import socketserver
import threading
import random
import os

PORT = 8000

class OSINTDataManager:
    def __init__(self):
        self.entities = [
            {"id": "police_unit_1", "name": "Police Unit 12-A", "type": "ems", "lat": 38.895, "lng": -77.0364, "gps": True, "status": "Active"},
            {"id": "ems_unit_1", "name": "EMS Ambulance 404", "type": "ems", "lat": 38.9021, "lng": -77.0450, "gps": True, "status": "Active"},
            {"id": "iss_satellite", "name": "ISS Satellite", "type": "satellites", "lat": 25.7617, "lng": -80.1918, "gps": True, "status": "Orbiting"},
            {"id": "camera_1", "name": "DOT CCTV - 14th St", "type": "cctv", "lat": 38.885, "lng": -77.032, "gps": False, "status": "Live"},
            {"id": "camera_2", "name": "DOT Camera 2", "type": "cctv", "lat": 38.9021, "lng": -77.0450, "gps": False, "status": "Live"}
        ]
        self.active_signals = []
        self.lock = threading.Lock()

    def update_gps(self):
        """Simulate GPS drift for GPS-enabled devices"""
        while True:
            with self.lock:
                for ent in self.entities:
                    if ent['gps']:
                        # Simulate GPS drift (realistic movement)
                        ent['lat'] += random.uniform(-0.0005, 0.001)
                        ent['lng'] += random.uniform(-0.001, 0.001)
            time.sleep(2)

    def update_signals(self):
        """Simulate signal activity from various sources"""
        signal_types = ['police', 'ems', 'satellites', 'cctv']
        while True:
            with self.lock:
                self.active_signals = []
                # Simulate police/EMS signals (randomly)
                for i in range(5):
                    if random.random() > 0.3:  # 70% chance of signal
                        sig_type = random.choice(signal_types)
                        base_lat = random.uniform(38.8, 38.95)
                        base_lng = random.uniform(-77.1, -76.9)
                        self.active_signals.append({
                            "id": f"signal_{int(time.time())}_{i}",
                            "name": f"{sig_type.upper()} Signal",
                            "type": sig_type,
                            "lat": base_lat,
                            "lng": base_lng,
                            "strength": random.uniform(40, 95),
                            "timestamp": time.time()
                        })
                # Add satellite signals (ISS)
                self.active_signals.append({
                    "id": "iss_satellite_01",
                    "name": "ISS Satellite",
                    "type": "satellites",
                    "lat": 25.7617,
                    "lng": -80.1918,
                    "strength": 100,
                    "timestamp": time.time()
                })
                # Add CCTV cameras
                self.active_signals.append({
                    "id": "cctv_1",
                    "name": "DOT Camera 1",
                    "type": "cctv",
                    "lat": 38.885,
                    "lng": -77.032,
                    "strength": 85,
                    "timestamp": time.time()
                })
                self.active_signals.append({
                    "id": "cctv_2",
                    "name": "DOT CCTV - 14th St",
                    "type": "cctv",
                    "lat": 38.9021,
                    "lng": -77.0450,
                    "strength": 75,
                    "timestamp": time.time()
                })
            time.sleep(2)

    def get_data(self):
        with self.lock:
            return self.entities

    def get_signals(self):
        with self.lock:
            return self.active_signals

# Global manager instance
manager = OSINTDataManager()

class OSINTHandler(http.server.SimpleHTTPRequestHandler):
    """Custom HTTP handler to serve static files and API endpoints"""
    def do_GET(self):
        if self.path == '/api/data':
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            self.wfile.write(json.dumps(manager.get_data()).encode())
            return
        elif self.path == '/api/signals':
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            self.wfile.write(json.dumps(manager.get_signals()).encode())
            return
        else:
            # Serve static files (index.html, logo.svg)
            super().do_GET()

def run_server():
    """Serves index.html and API endpoints"""
    # Start GPS simulation
    threading.Thread(target=manager.update_gps, daemon=True).start()
    # Start signal simulation
    threading.Thread(target=manager.update_signals, daemon=True).start()

    Handler = OSINTHandler
    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        print(f"📡 SignalEye OSINT API running at http://localhost:{PORT}")
        print("📡 Supports GPS tracking for EMS/Police units via GPS coordinates")
        httpd.serve_forever()

if __name__ == "__main__":
    run_server()
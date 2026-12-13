import urllib.request
import json
import threading
import time
import random
import http.server
import socketserver
import os

PORT = 8000

# SDR Device Support
SDR_DEVICES = {}
DEVICE_MODE = os.environ.get('SDR_MODE', 'simulated')  # 'simulated' or 'hackrf' or 'rtlsdr'

class SDRDevice:
    """Base class for SDR device abstraction."""
    def __init__(self, device_id, name, freq_range=(25e6, 2e9)):
        self.device_id = device_id
        self.name = name
        self.freq_range = freq_range
        self.is_listening = False
        self.signals = []

    def start_listening(self):
        """Start listening for signals on this device."""
        self.is_listening = True
        self.signals = []

    def stop_listening(self):
        """Stop listening for signals on this device."""
        self.is_listening = False

    def read_signals(self, duration=1.0):
        """Read signals for specified duration. Returns list of signal dicts."""
        return []

    def get_status(self):
        """Return device status dict."""
        return {"device_id": self.device_id, "name": self.name, "is_listening": self.is_listening, "mode": DEVICE_MODE}

class SimulatedSDR(SDRDevice):
    """Simulated SDR for development/testing without hardware."""
    def read_signals(self, duration=1.0):
        """Generate simulated RF signals."""
        signal_types = ['police', 'ems', 'fire', 'maritime', 'satellite', 'digital']
        signals = []
        num_signals = random.randint(3, 8)
        for i in range(num_signals):
            st = random.choice(signal_types)
            signals.append({
                "id": f"rf_signal_{int(time.time())}_{i}",
                "name": f"{st.upper()} Signal",
                "freq": round(random.uniform(self.freq_range[0], self.freq_range[1]), 3),
                "type": st,
                "lat": round(random.uniform(38.8, 38.95), 4),
                "lng": round(random.uniform(-77.1, -76.9), 4),
                "strength": round(random.uniform(40, 95), 1),
                "timestamp": time.time(),
                "simulated": True
            })
        self.signals = signals
        return signals

class HackRFDevice(SDRDevice):
    """HackRF SDR device support (simulated interface)."""
    def __init__(self, device_id, name):
        super().__init__(device_id, name, freq_range=(24e6, 6e9))
        # HackRF supports 24MHz - 6GHz

    def start_listening(self):
        """Initialize HackRF for listening."""
        self.is_listening = True
        print(f"[HackRF] Device {self.name} initialized at {self.freq_range}")

    def stop_listening(self):
        """Stop HackRF listening."""
        self.is_listening = False
        print(f"[HackRF] Device {self.name} stopped listening")

    def read_signals(self, duration=1.0):
        """Read HackRF signals (simulated - real would use SoapySDR/libhackrf)."""
        # In production, this would interface with libhackrf or SoapySDR
        return self._simulate_signals(duration)

    def _simulate_signals(self, duration):
        """Simulate HackRF signal capture."""
        signal_types = ['police', 'ems', 'fire', 'maritime', 'satellite', 'digital']
        signals = []
        num_signals = random.randint(3, 8)
        for i in range(num_signals):
            st = random.choice(signal_types)
            signals.append({
                "id": f"rf_signal_{int(time.time())}_{i}_{self.device_id}",
                "name": f"{st.upper()} Signal",
                "freq": round(random.uniform(self.freq_range[0], self.freq_range[1]), 3),
                "type": st,
                "lat": round(random.uniform(38.8, 38.95), 4),
                "lng": round(random.uniform(-77.1, -76.9), 4),
                "strength": round(random.uniform(40, 95), 1),
                "timestamp": time.time(),
                "simulated": True,
                "device": self.device_id
            })
        self.signals = signals
        return signals

class RTLSDRDevice(SDRDevice):
    """RTL-SDR device support (simulated interface)."""
    def __init__(self, device_id, name):
        super().__init__(device_id, name, freq_range=(24e6, 1.765e9))
        # RTL-SDR supports 24MHz - 1.765GHz

    def start_listening(self):
        """Initialize RTL-SDR for listening."""
        self.is_listening = True
        print(f"[RTL-SDR] Device {self.name} initialized at {self.freq_range}")

    def stop_listening(self):
        """Stop RTL-SDR listening."""
        self.is_listening = False
        print(f"[RTL-SDR] Device {self.name} stopped listening")

    def read_signals(self, duration=1.0):
        """Read RTL-SDR signals (simulated - real would use rtlsdr/librtlsdr)."""
        return self._simulate_signals(duration)

def init_sdr_devices():
    """Initialize SDR devices based on mode."""
    global SDR_DEVICES
    SDR_DEVICES = {}

    if DEVICE_MODE == 'hackrf':
        # Would auto-detect HackRF devices
        sdr = HackRFDevice(device_id="hackrf_0", name="HackRF One")
        sdr.start_listening()
        SDR_DEVICES["hackrf_0"] = sdr
        print("[SignalEye] HackRF device initialized")

    elif DEVICE_MODE == 'rtlsdr':
        # Would auto-detect RTL-SDR devices
        sdr = RTLSDRDevice(device_id="rtlsdr_0", name="RTL-SDR dongle")
        sdr.start_listening()
        SDR_DEVICES["rtlsdr_0"] = sdr
        print("[SignalEye] RTL-SDR device initialized")

    else:
        # Simulated mode - default for development
        sdr = SimulatedSDR(device_id="sim_0", name="SignalEye Simulator")
        sdr.start_listening()
        SDR_DEVICES["sim_0"] = sdr
        print("[SignalEye] Simulated mode active (no hardware required)")

# Initialize SDR devices on import
init_sdr_devices()

class OSINTDataManager:
    def __init__(self):
        self.entities = []
        self.active_signals = []
        self.aircraft_data = []
        self.simulated_data = {"maritime": [], "weather": [], "incidents": []}
        self.lock = threading.Lock()

    def fetch_opensky_aircraft(self):
        """Fetch live ADS-B aircraft data from OpenSky Network (no API key required)."""
        try:
            url = "https://opensky-network.org/api/states/all"
            req = urllib.request.Request(url, headers={'User-Agent': 'SignalEye-OSINT/1.0'})
            with urllib.request.urlopen(req, timeout=10) as response:
                data = json.loads(response.read().decode())
            aircraft_list = []
            if data and 'states' in data:
                for state in data['states']:
                    if state[5] is not None and state[6] is not None:
                        aircraft_list.append({
                            "id": f"aircraft_{state[0]}",
                            "name": state[1] or f"Flight {state[0][-6:]}",
                            "type": "aircraft",
                            "lat": float(state[6]),
                            "lng": float(state[5]),
                            "altitude": state[7] or 0,
                            "velocity": state[9] or 0,
                            "origin": state[2] or "Unknown",
                            "callsign": state[1] or "N/A",
                            "strength": round(random.uniform(60, 95), 1),
                            "timestamp": time.time()
                        })
            return aircraft_list
        except Exception as e:
            print(f"OpenSky API error: {e}")
            return []

    def update_simulated_entities(self):
        """Update simulated maritime, weather, and incident entities."""
        maritime_names = ["Container Vessel Alpha", "Tanker Bravo", "Cargo Charlie", "Tanker Delta", "Freighter Echo"]
        weather_cities = ["New York", "London", "Tokyo", "Sydney", "Cairo", "Moscow", "Rio de Janeiro", "Dubai"]
        incident_types = ["Earthquake", "Protest", "Wildfire", "Flood", "Security Alert", "Power Outage"]
        while True:
            maritime = []
            for i, name in enumerate(maritime_names):
                maritime.append({
                    "id": f"maritime_{i}", "name": name, "type": "maritime",
                    "lat": round(random.uniform(25, 45), 4), "lng": round(random.uniform(-80, -60), 4),
                    "strength": round(random.uniform(70, 95), 1), "speed": round(random.uniform(5, 20), 1),
                    "timestamp": time.time()
                })
            weather = []
            for i, city in enumerate(weather_cities):
                weather.append({
                    "id": f"weather_{i}", "name": city, "type": "weather",
                    "lat": round(random.uniform(30, 50), 4), "lng": round(random.uniform(-100, -70), 4),
                    "temperature": round(random.uniform(15, 35), 1), "wind_speed": round(random.uniform(5, 35), 1),
                    "pressure": round(random.uniform(990, 1030), 1), "timestamp": time.time()
                })
            incidents = []
            for i in range(6):
                incidents.append({
                    "id": f"incident_{i}", "name": f"{random.choice(incident_types)} Event",
                    "type": "incident", "lat": round(random.uniform(-60, 70), 4),
                    "lng": round(random.uniform(-180, 180), 4), "severity": random.choice(["Low", "Medium", "High", "Critical"]),
                    "timestamp": time.time()
                })
            with self.lock:
                self.simulated_data = {"maritime": maritime, "weather": weather, "incidents": incidents}
            time.sleep(30)

    def update_aircraft(self):
        """Continuously fetch real aircraft data from OpenSky."""
        while True:
            aircraft = self.fetch_opensky_aircraft()
            with self.lock:
                self.aircraft_data = aircraft
            time.sleep(10)

    def generate_signals_from_devices(self):
        """Generate signals from connected SDR devices."""
        all_signals = []
        with self.lock:
            for device_id, device in SDR_DEVICES.items():
                if device.is_listening:
                    signals = device.read_signals(duration=0.5)
                    for s in signals:
                        s['device'] = device_id
                        all_signals.append(s)

            # Also include simulated signals if no devices or in simulated mode
            if not all_signals and DEVICE_MODE != 'hackrf' and DEVICE_MODE != 'rtlsdr':
                sig_device = list(SDR_DEVICES.values())[0]
                signals = sig_device.read_signals(duration=0.5)
                for s in signals:
                    s['device'] = device_id
                    all_signals.append(s)

            self.active_signals = all_signals

    def get_all_data(self):
        with self.lock:
            return {
                "entities": self.entities,
                "aircraft": getattr(self, 'aircraft_data', []),
                "maritime": self.simulated_data["maritime"],
                "weather": self.simulated_data["weather"],
                "incidents": self.simulated_data["incidents"],
                "active_signals": self.active_signals
            }

    def get_device_status(self):
        """Get status of all SDR devices."""
        with self.lock:
            return {did: dev.get_status() for did, dev in SDR_DEVICES.items()}

manager = OSINTDataManager()

class OSINTHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/api/data':
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            self.wfile.write(json.dumps(manager.get_all_data()).encode())
            return
        elif self.path == '/api/signals':
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            self.wfile.write(json.dumps(manager.active_signals).encode())
            return
        elif self.path == '/api/devices':
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            self.wfile.write(json.dumps(manager.get_device_status()).encode())
            return
        else:
            super().do_GET()

def run_server():
    threading.Thread(target=manager.update_simulated_entities, daemon=True).start()
    threading.Thread(target=manager.update_aircraft, daemon=True).start()
    threading.Thread(target=lambda: [manager.generate_signals_from_devices() or time.sleep(0.5) for _ in iter(int, 1)]).start()
    Handler = OSINTHandler
    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        print(f"📡 SignalEye OSINT API running at http://localhost:{PORT}")
        print("📡 OpenSky Network ADS-B integration active")
        print("📡 Weather and maritime simulation active")
        if DEVICE_MODE != 'simulated':
            print(f"📡 SDR Mode active: {DEVICE_MODE}")
        else:
            print("📡 Simulated mode active (no hardware required)")
        print("📡 Real-time signal processing ready")
        httpd.serve_forever()

if __name__ == "__main__":
    run_server()
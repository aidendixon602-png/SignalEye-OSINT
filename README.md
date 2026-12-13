<div align="center">

  <img src="logo.svg" width="120" alt="SignalEye Logo">

  <h1>SignalEye OSINT Platform</h1>
  <p><strong>Advanced Global RF Signal Tracking & Open-Source Intelligence Command Center</strong></p>

  <p>
    <img src="https://img.shields.io/badge/status-active-success.svg" alt="Status">
    <img src="https://img.shields.io/badge/python-3.8%2B-blue.svg" alt="Python">
    <img src="https://img.shields.io/badge/MapLibre-GL-orange.svg" alt="MapLibre">
    <img src="https://img.shields.io/badge/license-MIT-green.svg" alt="License">
  </p>
</div>

---

## 🌐 Overview

**SignalEye** is a real-time, cross-platform OSINT (Open-Source Intelligence) and Software-Defined Radio (SDR) tracking platform. Designed with an architecture mirroring professional intelligence dashboards, SignalEye aggregates live RF spectrum data, ADS-B aircraft telemetry, maritime AIS feeds, global weather patterns, and real-time seismic/security incidents onto a high-performance 3D MapLibre globe.

---

## ✨ Key Features

- **📡 Multi-Device SDR Abstraction Layer**: Supports simulated mode (default, no hardware required), HackRF One (24MHz–6GHz), and RTL-SDR dongles (24MHz–1.765GHz) with hot-swappable device monitoring (`/api/devices`).
- **✈️ Real-Time ADS-B Aircraft Tracking**: Direct integration with the OpenSky Network API for live global flight telemetry (altitude, velocity, origin, callsigns).
- **⚓ Maritime AIS & Weather Overlays**: Live tracking of marine vessels, container ships, tankers, and global meteorological conditions.
- **🚨 Global Incident & Security Alerts**: Real-time monitoring of earthquakes, civil events, security alerts, and power outages.
- **🌍 3D Globe Visualization**: Powered by MapLibre GL JS with tactical satellite tile sources, custom SVG markers, and color-coded signal categorizations.
- **🎨 Categorized Color Coding**:
  - 🔴 **Police / EMS / Fire**: Emergency services
  - 🟡 **Aircraft**: ADS-B flights
  - 🟣 **Maritime**: Marine vessels
  - 🔵 **CCTV**: Public traffic camera feeds
  - 🟢 **General RF**: Active spectrum scans

---

## 🏛️ Architecture

```
SignalEye-OSINT/
├── engine/              # Backend server & SDR telemetry daemon
│   ├── engine.py        # Multi-threaded HTTP server & SDR device handlers
│   └── server.py        # Core API router & data aggregator
├── src/
│   └── components/      # Frontend MapLibre 3D globe & telemetry dashboard
│       └── index.html   # Responsive UI with layer toggles & live news ticker
├── logo.svg             # Brand logo asset
└── README.md            # Project documentation
```

---

## 🚀 Quick Start

1. **Clone the Repository**:
   ```bash
   git clone https://github.com/aidendixon602-png/SignalEye-OSINT.git
   cd SignalEye-OSINT
   ```

2. **Start the Backend Intelligence Engine**:
   ```bash
   python engine/engine.py
   ```
   *(The server will start at `http://localhost:8000` with simulated SDR mode and OpenSky integration active).*

3. **Launch the Frontend Dashboard**:
   Open `src/components/index.html` in any modern web browser or serve via HTTP server:
   ```bash
   python -m http.server 8080
   ```
   Navigate to `http://localhost:8080/src/components/index.html`.

---

## 🔌 API Endpoints

- `GET /api/data` — Consolidated feed of all active signals, aircraft, maritime vessels, weather, and incidents.
- `GET /api/signals` — Real-time active RF spectrum signal array.
- `GET /api/devices` — Status of all connected SDR hardware devices and simulation modes.

---

## 📜 Attribution

🤖 Generated with [Claude Code](https://claude.com/claude-code)  
Co-Authored-By: Claude Opus 4.5 <noreply@anthropic.com>

<div align="center">

  <img src="logo.svg" width="160" alt="SignalEye Logo">

  <h1>👁️ SignalEye OSINT Command Center</h1>
  <p><strong>Advanced Global RF Spectrum Tracking & Real-Time Intelligence Platform</strong></p>

  <p>
    <a href="https://github.com/aidendixon602-png/SignalEye-OSINT"><img src="https://img.shields.io/badge/status-OPERATIONAL-22c55e.svg" alt="Status"></a>
    <img src="https://img.shields.io/badge/architecture-OSIRIS-blueviolet.svg" alt="Architecture">
    <img src="https://img.shields.io/badge/python-3.8%2B-blue.svg" alt="Python">
    <img src="https://img.shields.io/badge/3D-MapLibre-orange.svg" alt="MapLibre">
  </p>
</div>

---

<div align="center">
  <h3>⚡ LIVE DATA STREAM | GLOBAL SURVEILLANCE | RF ANALYSIS</h3>
  <p><i>Integrating professional intelligence-grade data streams into a single, high-performance tactical interface.</i></p>
</div>

---

## 🛰️ Intelligence Layers
*Mirroring professional-grade platforms like **Osiris**.*

| Layer | Intelligence Source | Tactical Status |
| :--- | :--- | :--- |
| **Maritime** | Live AIS Vessel Telemetry | 🟢 ACTIVE |
| **Aircraft** | OpenSky ADS-B Feeds | 🟢 ACTIVE |
| **Satellites** | Orbital Tracking | 🟢 ACTIVE |
| **Weather** | Atmospheric/Wind Overlays | 🟢 ACTIVE |
| **CCTV** | Public Traffic Feeds | 🟢 ACTIVE |
| **Incidents** | Global Seismic/Security Events | 🟢 ACTIVE |

---

## 📡 Hardware & SDR Support
**SignalEye** provides a unified abstraction layer for diverse radio hardware.

*   **Mode: `simulated`** (Default) — Zero-hardware development environment.
*   **Mode: `hackrf`** — Full-spectrum capture (24MHz–6GHz).
*   **Mode: `rtlsdr`** — Wideband VHF/UHF support (24MHz–1.765GHz).

```bash
# Set device mode via environment variable
export SDR_MODE='hackrf'
python engine/engine.py
```

---

## 🏛️ Tactical Architecture

```text
SIGNALEYE_ROOT/
├── engine/              # Telemetry Daemons & API Gateways
│   ├── engine.py        # SDR Abstraction & Data Managers
│   └── server.py        # OSINT Aggregator
├── src/components/      # 3D Tactical Frontend
│   └── index.html       # MapLibre Globe & Layer Controller
└── logo.svg             # Tactical Asset
```

---

## 🚀 Deployment

```bash
# 1. Initialize Intelligence Engine
python engine/engine.py

# 2. Launch Tactical Frontend
python -m http.server 8080
# Access dashboard at: http://localhost:8080/src/components/index.html
```

---

<div align="center">
  <p><i>"See the unseen."</i></p>
  <p>🤖 Generated with <a href="https://claude.com/claude-code">Claude Code</a> | Co-Authored-By: Claude Opus 4.5</p>
</div>

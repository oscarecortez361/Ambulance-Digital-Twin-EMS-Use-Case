# 🚑 Ambulance Digital Twin — EMS Use Case

A portfolio project exploring how digital twins and robotics simulation can represent the interior of an ambulance, track operational state, and support safer workflow testing before changes are introduced into a real emergency vehicle.

This repository grows out of an **ITAI 4371 Digital Twins & Virtual Simulation** course use case and combines my EMS background with AI, robotics, and NVIDIA simulation concepts.

> **Portfolio note:** The original course work was team-based. This repository is my personal reconstruction and extension of the ambulance digital-twin use case and does **not** claim sole authorship of the overall team project.

## 🎯 Project idea

An ambulance is a small, fast-moving clinical workspace where people, equipment, supplies, and patient-care tasks compete for limited space. A digital twin can provide a safe virtual environment to study that workspace before changing the physical ambulance.

The concept models:

- Ambulance interior zones and equipment locations
- Patient and provider position/state
- Medical-device and environmental sensor data
- Equipment availability and readiness
- Workflow events during transport
- Safety alerts and operational constraints
- Robotics and automation concepts that can be tested virtually first

## 🧠 Why a digital twin?

A traditional 3D model shows what an ambulance **looks like**. A digital twin adds changing operational state so the virtual ambulance can reflect what is happening over time.

```mermaid
flowchart LR
    A[Ambulance / Simulated Sensors] --> B[Telemetry & Events]
    B --> C[Digital Twin State]
    C --> D[Rules / Analytics]
    D --> E[Dashboard & Alerts]
    C --> F[Virtual Simulation]
    F --> G[Workflow / Robotics Testing]
```

## 🚑 Example twin state

The starter simulator tracks values such as:

- vehicle speed
- cabin temperature
- patient heart rate and SpO2
- oxygen-cylinder level
- monitor/defibrillator readiness
- stretcher lock state
- rear-door state
- equipment inventory status
- alert conditions

The data in this repository is **synthetic** and is not real patient information.

## 🤖 NVIDIA / robotics connection

The course work connected digital-twin concepts with tools such as **NVIDIA Isaac Sim** and **NVIDIA Omniverse**. A future 3D implementation could use a simulated ambulance interior to test:

- robot or assistive-device movement in tight spaces
- collision and reachability constraints
- sensor placement
- equipment-access paths
- human/robot workflow interactions
- sim-to-real limitations before physical deployment

## 📁 Repository structure

```text
.
├── README.md
├── data/
│   └── sample_ambulance_state.csv
├── docs/
│   ├── ARCHITECTURE.md
│   ├── COURSE_CONTEXT_AND_ATTRIBUTION.md
│   └── ROADMAP.md
└── src/
    └── ambulance_twin.py
```

## ▶️ Run the starter simulator

```bash
python src/ambulance_twin.py
```

The current starter version uses only the Python standard library.

## 🛡️ Safety and scope

This is an **educational simulation and portfolio prototype**. It is not a medical device, patient-monitoring system, emergency-response product, or validated clinical decision-support tool. Real-world EMS deployment would require hardware validation, cybersecurity controls, clinical review, human-factors testing, and compliance with applicable medical and safety requirements.

## 🗺️ Roadmap

1. Synthetic ambulance telemetry and digital-twin state model
2. Rules-based operational and safety alerts
3. Dashboard and event timeline
4. 2D/3D ambulance layout model
5. NVIDIA Isaac Sim / Omniverse scene concept
6. Equipment-access and workflow simulation
7. Optional robotics or assistive-device simulation
8. Predictive maintenance and anomaly-detection experiments

## 👤 Author

**Oscar Cortez**  
Marine Corps Veteran • Former EMS professional • AI & Robotics Engineering  
Houston Community College

---

Built as a portfolio extension of concepts explored in **ITAI 4371 — Digital Twins & Virtual Simulation**.

"""Synthetic ambulance digital-twin demo.

This module is an educational portfolio example. It models a few changing
operational fields and prints snapshots so the repository has an executable
starting point without connecting to real vehicles, devices, or patient data.
"""

from dataclasses import asdict, dataclass
from datetime import datetime, timezone
import json
import random
import time


@dataclass
class AmbulanceTwinState:
    timestamp: str
    vehicle_speed_mph: float
    cabin_temperature_f: float
    stretcher_locked: bool
    rear_door_closed: bool
    monitor_available: bool
    oxygen_supply_percent: float
    equipment_items_ready: int


def make_snapshot() -> AmbulanceTwinState:
    """Create one synthetic digital-twin state snapshot."""
    return AmbulanceTwinState(
        timestamp=datetime.now(timezone.utc).isoformat(),
        vehicle_speed_mph=round(random.uniform(0, 55), 1),
        cabin_temperature_f=round(random.uniform(66, 82), 1),
        stretcher_locked=random.choice([True, True, True, False]),
        rear_door_closed=random.choice([True, True, True, False]),
        monitor_available=random.choice([True, True, True, False]),
        oxygen_supply_percent=round(random.uniform(35, 100), 1),
        equipment_items_ready=random.randint(12, 16),
    )


def summarize(state: AmbulanceTwinState) -> list[str]:
    """Return simple demo observations about the simulated state."""
    notes: list[str] = []

    if state.vehicle_speed_mph > 0 and not state.rear_door_closed:
        notes.append("Demo inconsistency: vehicle moving while rear door is open")

    if state.vehicle_speed_mph > 0 and not state.stretcher_locked:
        notes.append("Demo inconsistency: vehicle moving while stretcher is unlocked")

    if not state.monitor_available:
        notes.append("Equipment status: monitor marked unavailable in simulation")

    if not notes:
        notes.append("No demo inconsistencies detected in this snapshot")

    return notes


def main(samples: int = 5, delay_seconds: float = 0.5) -> None:
    print("Ambulance Digital Twin — synthetic demo\n")

    for index in range(1, samples + 1):
        state = make_snapshot()
        payload = asdict(state)
        payload["observations"] = summarize(state)

        print(f"Snapshot {index}")
        print(json.dumps(payload, indent=2))
        print("-" * 60)
        time.sleep(delay_seconds)


if __name__ == "__main__":
    main()

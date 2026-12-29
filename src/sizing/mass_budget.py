import json
import math
from pathlib import Path

G0 = 9.80665  # Standard gravity (m/s^2)


def calculate_mass_budget(config_path: str = "config/mission_baseline.json") -> dict:
    data = json.loads(Path(config_path).read_text())["mass"]

    cbe_dry_mass = (
        data["payload_kg"]
        + data["avionics_kg"]
        + data["structure_kg"]
        + data["power_sys_kg"]
        + data["thermal_sys_kg"]
        + data["propulsion_dry_kg"]
    )

    margin_factor = data["nasa_dry_mass_margin"]
    dry_mass_with_margin = cbe_dry_mass * (1.0 + margin_factor)

    mass_ratio = math.exp(data["delta_v_m_s"] / (data["isp_s"] * G0))
    wet_mass = dry_mass_with_margin * mass_ratio
    propellant_mass = wet_mass - dry_mass_with_margin

    return {
        "cbe_dry_mass_kg": round(cbe_dry_mass, 2),
        "nasa_margin_pct": round(margin_factor * 100, 1),
        "dry_mass_with_margin_kg": round(dry_mass_with_margin, 2),
        "propellant_mass_kg": round(propellant_mass, 2),
        "wet_mass_kg": round(wet_mass, 2),
    }


if __name__ == "__main__":
    result = calculate_mass_budget()
    print("=== LUNAR MASS BUDGET ===")
    for k, v in result.items():
        print(f"  {k}: {v}")

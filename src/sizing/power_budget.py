import json
import math
from pathlib import Path


def calculate_power_budget(config_path: str = "config/mission_baseline.json") -> dict:
    p = json.loads(Path(config_path).read_text())["power"]

    shadow_energy_wh = p["nominal_load_w"] * p["shadow_duration_hr"]
    required_battery_wh = shadow_energy_wh / (p["battery_dod"] * p["battery_efficiency"])

    incidence_rad = math.radians(p["sun_incidence_deg"])
    effective_flux = p["solar_flux_w_m2"] * math.cos(incidence_rad)
    required_solar_w = p["nominal_load_w"] * 1.25
    solar_array_area_m2 = required_solar_w / (effective_flux * p["solar_cell_efficiency"])

    return {
        "shadow_energy_wh": round(shadow_energy_wh, 2),
        "required_battery_wh": round(required_battery_wh, 2),
        "effective_solar_flux_w_m2": round(effective_flux, 2),
        "required_solar_array_m2": round(solar_array_area_m2, 2),
    }


if __name__ == "__main__":
    result = calculate_power_budget()
    print("=== LUNAR POWER BUDGET ===")
    for k, v in result.items():
        print(f"  {k}: {v}")

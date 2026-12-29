import json
import math
from pathlib import Path

C = 299792458.0
K_BOLTZMANN_DB = -228.6


def calculate_link_budget(config_path: str = "config/mission_baseline.json") -> dict:
    c = json.loads(Path(config_path).read_text())["comms"]

    tx_power_dbw = 10.0 * math.log10(c["tx_power_w"])
    eirp_dbw = tx_power_dbw + c["tx_antenna_gain_dbi"]

    dist_m = c["distance_km"] * 1000.0
    freq_hz = c["frequency_ghz"] * 1e9
    fspl_db = 20.0 * math.log10(4.0 * math.pi * dist_m * freq_hz / C)

    rx_power_dbw = eirp_dbw - fspl_db + c["rx_antenna_gain_dbi"] - c["system_losses_db"]

    data_rate_db = 10.0 * math.log10(c["data_rate_bps"])
    noise_temp_db = 10.0 * math.log10(c["system_noise_temp_k"])
    eb_n0_db = rx_power_dbw - K_BOLTZMANN_DB - noise_temp_db - data_rate_db
    link_margin_db = eb_n0_db - c["required_eb_n0_db"]

    return {
        "eirp_dbw": round(eirp_dbw, 2),
        "fspl_db": round(fspl_db, 2),
        "rx_power_dbw": round(rx_power_dbw, 2),
        "eb_n0_db": round(eb_n0_db, 2),
        "link_margin_db": round(link_margin_db, 2),
        "meets_3db_req": link_margin_db >= 3.0,
    }


if __name__ == "__main__":
    result = calculate_link_budget()
    print("=== EARTH-MOON RF LINK BUDGET ===")
    for k, v in result.items():
        print(f"  {k}: {v}")

import json
from pathlib import Path
from src.sizing.mass_budget import calculate_mass_budget
from src.sizing.power_budget import calculate_power_budget
from src.sizing.link_budget import calculate_link_budget


def test_req_sys_01_nasa_dry_mass_margin():
    """REQ-SYS-01: Dry mass margin must be >= 30% for early PDR."""
    res = calculate_mass_budget()
    assert res["nasa_margin_pct"] >= 30.0


def test_req_com_01_rf_link_margin():
    """REQ-COM-01: Earth-to-Moon X-band link margin must be >= 3.0 dB."""
    res = calculate_link_budget()
    assert res["link_margin_db"] >= 3.0
    assert res["meets_3db_req"] is True


def test_req_pwr_01_solar_array_fits_lander():
    """REQ-PWR-01: Required solar array area must fit within lander surface area."""
    cfg = json.loads(Path("config/mission_baseline.json").read_text())
    res = calculate_power_budget()
    assert res["required_solar_array_m2"] <= cfg["geometry"]["surface_area_m2"]

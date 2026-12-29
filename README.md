# Lunar South Pole Mission Concept — Digital Twin (`lunar-mca-digital-twin`)

![CI](https://github.com/ilex-dallascollege-travis/lunar-mca-digital-twin/actions/workflows/ci.yml/badge.svg)

Parametric systems engineering engine, C++17 flight software state machine, and Preliminary Design Review (PDR) artifact suite for an Artemis-class Lunar South Pole crater exploration lander.

## Mission Suite Architecture
This repository is the **Core Systems Hub** of a three-repository lunar mission architecture:
1. **`lunar-mca-digital-twin` (This Repo):** Mass, power, and RF link budgets (Python), ConOps Flight Software FSM with fault injection (C++17), and NASA PDR documentation.
2. **`lunar-night-thermal-sim`:** 336-hour transient thermal and battery survival model for the 14-day lunar night.
3. **`lunar-trn-hazard-sim`:** Terrain-Relative Navigation (TRN) crater/boulder hazard detection and divert trajectory planner.

## Baseline Sizing Results
| Metric | Value | Requirement / Margin |
| :--- | :--- | :--- |
| **Dry Mass (CBE / +30% Margin)** | 78.0 kg / 101.4 kg | >= 30% NASA PDR Margin (PASS) |
| **Wet Mass (Delta-v = 2100 m/s)** | 200.11 kg | Isp = 315 s |
| **Shadow Battery Capacity** | 8,500 Wh | 72-hr shadow survival @ 80% DoD |
| **Solar Array Area** | 1.08 m² | Fits 6.5 m² lander surface (PASS) |
| **X-Band Earth-Moon Link Margin** | 20.45 dB | >= 3.0 dB @ 250 kbps (PASS) |

## Requirements Verification Matrix (RVM)
| Req ID | Requirement | Verification Method | Status |
| :--- | :--- | :--- | :--- |
| **REQ-SYS-01** | Dry mass margin >= 30% | Automated Analysis (`pytest`) | PASS |
| **REQ-COM-01** | Earth-Moon RF link margin >= 3 dB | Automated Analysis (`pytest`) | PASS |
| **REQ-PWR-01** | Required solar array fits lander surface | Automated Analysis (`pytest`) | PASS |
| **REQ-FSW-01** | Autonomous `SAFE_MODE` & load shedding on bus < 24V | Fault Injection (`C++17`) | PASS |

## Quick Start
```bash
python -m pytest -v
g++ -std=c++17 src/fsw/main.cpp -o fsw_sim
./fsw_sim


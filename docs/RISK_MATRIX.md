# 5x5 NASA Mission Risk Matrix

| Risk ID | Risk Description | Likelihood (1-5) | Consequence (1-5) | Mitigation Strategy |
| :--- | :--- | :---: | :---: | :--- |
| **RSK-01** | Lunar regolith dust abrasion on solar arrays & joints | 4 | 3 | Sealed actuators + 25% solar recharge margin |
| **RSK-02** | Battery voltage sag during 72-hr PSR shadow crossing | 3 | 5 | Autonomous C++17 `SAFE_MODE` load shedding (< 24V) |
| **RSK-03** | Landing on slope > 10 deg or boulder field | 2 | 5 | Terrain-Relative Navigation (TRN) divert (`lunar-trn-hazard-sim`) |
| **RSK-04** | Electronics freezing below -40 C during lunar night | 3 | 4 | MLI blanketing + survival heaters (`lunar-night-thermal-sim`) |

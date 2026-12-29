#include "state_machine.hpp"
#include <cassert>
#include <iostream>

int main() {
    FlightSoftwareFSM fsw;

    std::cout << "=== C++17 FLIGHT SOFTWARE CONOPS & FAULT INJECTION ===\n";
    fsw.monitor_health(1, 28.0, true); // LAUNCH
    fsw.advance_nominal();
    fsw.monitor_health(2, 27.8, true); // TRANS_LUNAR
    fsw.advance_nominal();
    fsw.monitor_health(3, 27.5, true); // DESCENT
    fsw.advance_nominal();
    fsw.monitor_health(4, 27.2, true); // SURFACE_OPS

    // Inject low-voltage fault (< 24.0 V) to verify REQ-FSW-01
    fsw.monitor_health(5, 22.4, true);

    assert(fsw.state == MissionState::SAFE_MODE);
    assert(fsw.power_load_w == 25.0);
    std::cout << "PASS: REQ-FSW-01 verified (Autonomous SAFE_MODE & load shedding).\n";
    return 0;
}

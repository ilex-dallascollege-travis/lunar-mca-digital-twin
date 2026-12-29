#pragma once
#include <iostream>
#include <string>

enum class MissionState {
    LAUNCH,
    TRANS_LUNAR,
    DESCENT,
    SURFACE_OPS,
    SAFE_MODE
};

inline std::string state_to_string(MissionState s) {
    switch (s) {
        case MissionState::LAUNCH:      return "LAUNCH";
        case MissionState::TRANS_LUNAR: return "TRANS_LUNAR";
        case MissionState::DESCENT:     return "DESCENT";
        case MissionState::SURFACE_OPS: return "SURFACE_OPS";
        case MissionState::SAFE_MODE:   return "SAFE_MODE";
    }
    return "UNKNOWN";
}

class FlightSoftwareFSM {
public:
    MissionState state = MissionState::LAUNCH;
    double power_load_w = 85.0;
    bool fault_latched = false;

    void advance_nominal() {
        if (state == MissionState::SAFE_MODE) return;
        switch (state) {
            case MissionState::LAUNCH:      state = MissionState::TRANS_LUNAR; break;
            case MissionState::TRANS_LUNAR: state = MissionState::DESCENT; break;
            case MissionState::DESCENT:     state = MissionState::SURFACE_OPS; break;
            default: break;
        }
    }

    void monitor_health(int tick, double bus_voltage_v, bool comm_ok) {
        if (bus_voltage_v < 24.0 || !comm_ok) {
            state = MissionState::SAFE_MODE;
            power_load_w = 25.0; // Shed non-essential payload loads
            fault_latched = true;
        }
        std::cout << "{\"tick\":" << tick
                  << ",\"state\":\"" << state_to_string(state) << "\""
                  << ",\"bus_v\":" << bus_voltage_v
                  << ",\"load_w\":" << power_load_w
                  << ",\"fault\":" << (fault_latched ? "true" : "false")
                  << "}\n";
    }
};

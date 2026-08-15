"""
smoke_test.py -- End-to-end pipeline smoke test (no server needed)
=================================================================
Run this directly to verify the full AI pipeline works:

  cd ai_simulator
  python smoke_test.py

It will:
  1. Start a simulator in NORMAL mode and collect 12 readings
  2. Print tick-by-tick output (sensors + anomaly + risk score)
  3. Trigger HIGH_VIBRATION and collect 10 more readings
  4. Confirm risk score rises and severity eventually hits WARNING/CRITICAL
"""

import sys
import os
import time

sys.path.insert(0, os.path.dirname(__file__))

from pipeline import MachineSession

GREEN  = "\033[92m"
YELLOW = "\033[93m"
RED    = "\033[91m"
RESET  = "\033[0m"
BOLD   = "\033[1m"

SEVERITY_COLOR = {
    "NORMAL":   GREEN,
    "WARNING":  YELLOW,
    "CRITICAL": RED,
}


def color_severity(s: str) -> str:
    c = SEVERITY_COLOR.get(s, "")
    return f"{c}{BOLD}{s}{RESET}"


def print_reading(label: str, out: dict) -> None:
    sev = out["severity"]
    print(
        f"  [{label:>3}]  "
        f"temp={out['temperature']:5.1f}C  "
        f"vib={out['vibration']:4.2f}mm/s  "
        f"risk={out['risk_score']:3d}  "
        f"anomaly={str(out['anomaly_detected']):<5}  "
        f"severity={color_severity(sev):<20}  "
        f"type={out['anomaly_type']}"
    )
    if out["anomaly_detected"]:
        for f in out["contributing_factors"]:
            print(f"          -> {f}")
        print(f"          => {out['recommended_action']}")


def main() -> None:
    print(f"\n{BOLD}=== TwinGuard AI Smoke Test ==={RESET}\n")
    session = MachineSession("M001")

    print(f"{BOLD}Phase 1: Normal operation (12 ticks){RESET}")
    for i in range(12):
        time.sleep(1.05)
        out = session.get_current_output()
        print_reading(f"N{i+1}", out)

    print(f"\n{BOLD}Phase 2: Triggering HIGH_VIBRATION fault...{RESET}\n")
    session.trigger_fault("high_vibration")

    max_risk = 0
    final_severity = "NORMAL"
    for i in range(12):
        time.sleep(1.05)
        out = session.get_current_output()
        print_reading(f"F{i+1}", out)
        if out["risk_score"] > max_risk:
            max_risk = out["risk_score"]
            final_severity = out["severity"]

    print(f"\n{BOLD}=== Results ==={RESET}")
    print(f"  Peak risk score : {max_risk}")
    print(f"  Final severity  : {color_severity(final_severity)}")

    passed = max_risk >= 26   # should at least reach WARNING
    status = f"{GREEN}PASSED{RESET}" if passed else f"{RED}FAILED{RESET}"
    print(f"  Test outcome    : {BOLD}{status}{RESET}")

    session.stop()
    print()


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Automated FMEA Risk Priority Number (RPN) Scorer.
Evaluates YAML failure-mode models and outputs a prioritized Markdown risk report.
"""

import sys
import yaml


def classify_risk(rpn: int) -> str:
    if rpn >= 200:
        return "CRITICAL"
    if rpn >= 120:
        return "HIGH"
    return "MODERATE"


def validate_score(value: int, field_name: str) -> int:
    score = int(value)
    if not 1 <= score <= 10:
        raise ValueError(f"{field_name} must be between 1 and 10, got {score}")
    return score


def evaluate_fmea(filepath: str) -> int:
    with open(filepath, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f)

    service = data.get("service_name", "unknown-service")
    owner = data.get("owner_team", "platform-sre")
    modes = data.get("failure_modes", [])

    scored = []
    critical_count = 0

    for item in modes:
        s = validate_score(item["severity"], "severity")
        o = validate_score(item["occurrence"], "occurrence")
        d = validate_score(item["detection"], "detection")
        rpn = s * o * d
        tier = classify_risk(rpn)
        if tier == "CRITICAL":
            critical_count += 1
        scored.append((rpn, tier, item))

    scored.sort(key=lambda x: x[0], reverse=True)

    print(f"# FMEA Risk Assessment: `{service}` (Owner: `{owner}`)\n")
    print("| RPN | Risk Tier | Subsystem | Failure Mode | Required Engineering Action |")
    print("| :---: | :--- | :--- | :--- | :--- |")
    for rpn, tier, item in scored:
        print(
            f"| **{rpn}** | {tier} | {item['subsystem']} | "
            f"{item['failure_mode']} | {item['mitigation']} |"
        )

    return 1 if critical_count > 0 else 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 scripts/calculate_rpn.py <path-to-fmea-model.yaml>")
        sys.exit(2)
    sys.exit(evaluate_fmea(sys.argv[1]))

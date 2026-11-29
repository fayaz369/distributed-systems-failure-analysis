# distributed-systems-failure-analysis

An evidence-driven **Failure Mode and Effects Analysis (FMEA)** framework for identifying reliability risks before they become production incidents. Modern systems rarely fail because of a single isolated defect; failure usually emerges through interactions across application code, container platforms, API gateways, networks, databases, downstream dependencies, deployment pipelines, and operational decisions.

**Failure-first engineering** is my practical approach to asking critical questions before production answers them for us:
- **How can the system fail** across service and infrastructure boundaries?
- **What is the customer and operational blast radius** if it does?
- **Will existing controls prevent or detect the failure** before users are impacted?
- **Which concrete engineering action** will materially reduce the risk?

This repository applies FMEA to cloud-native services and distributed systems, treating FMEA as an **active engineering decision framework**, not a compliance spreadsheet.

---

## Repository Structure

```text
distributed-systems-failure-analysis/
├── README.md                        # Failure-first FMEA philosophy and usage guide
├── requirements.txt                 # Python dependencies
├── models/
│   └── java-middleware-fmea.yaml    # Synthetic Java middleware FMEA definition
├── scripts/
│   └── calculate_rpn.py             # CLI tool to compute RPN scores (S × O × D)
└── patterns/
    └── resilience4j-baseline.yaml   # Standardized circuit breaker, bulkhead & timeout defaults
```

## Quickstart

Install dependencies and run the risk scorer against the synthetic Java middleware model (exits with status `1` if any failure mode scores `RPN >= 200`):

```bash
pip install -r requirements.txt
python3 scripts/calculate_rpn.py models/java-middleware-fmea.yaml
```

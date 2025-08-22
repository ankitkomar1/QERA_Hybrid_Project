# QERA-Hybrid: Quantum-Enabled Resource Allocation with Fairness-Aware Scheduling

This project implements the QERA-Hybrid framework for healthcare resource allocation.

## Components
- **QPAC (Quantum-assisted Patient Allocation Core)**: Converts patient-resource allocation into QUBO and solves with D-Wave simulator.
- **FAIR-SCHED (Fairness-Aware Scheduling Optimizer)**: Ensures fair scheduling across patients based on urgency and wait time.

## Dataset
- `dataset/healthcare_data.csv`: Synthetic dataset of 1000 patients with urgency, wait time, resource type, and cost.

## Run
```bash
python main.py
```

## Output
- Allocation results with fairness index and utilization statistics.

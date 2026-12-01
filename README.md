# Swarm Alignment Collapse
## Studying Active Matter & Adversarial Vicsek Swarms

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24723729-blue.svg)](https://doi.org/10.5281/zenodo.24723729)

A 2D Vicsek active-matter simulation studying how non-conforming "rebel" agents disrupt or reshape emergent flock alignment after a delayed wake-up trigger (`wake_up_frame = 150`).

📄 **[Read the Full Research Paper (PDF)](./Swarm_Coordination.pdf)** | 📓 **[View Lab Logs](./lab_log.md)**

---

## Key Findings

- **Critical Overthrow Threshold (22% Rebels):** At least `22%` of agents must act as randomized spinners (`random_spin`) to collapse global swarm alignment (`< 0.30`) at least `50%` of the time (`56.0%` collapse rate over 100 runs).
- **Collapse Speed Scales 20×:** Increasing `random_spin` rebels from `10%` to `100%` cuts average collapse time from `108.00 ± 47.04` frames down to `5.43 ± 0.59` frames.
- **Order from Dissent:** When `90%` of rebels share an identical spin speed (`sync_spin`), they synchronize into a globally aligned rotating state (`0.919` average alignment), whereas randomized spin speeds cause instant collapse.

![Collapse Rate and Time to Collapse](./collapse_dynamics.png)

---

## How to Cite

> Banerjee, K. (2026). *Swarm Coordination: Finding Thresholds of Collapse and how Fast it Happens* (v1.0.0). Zenodo. https://doi.org

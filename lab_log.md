# Simulation Log
**Date:** November 28th, 2026  
**Notes:** Before Straight-line rebels were added.

---

### Parameters
* **N:** `100`
* **L:** `10.0`
* **V:** `0.1`
* **R:** `1.0`
* **noise:** `0.2`
* **Rebel Fraction:** `0.90`

---

### Alignment Metrics

| Metric | Value |
| :--- | :---: |
| **On wake up frame alignment** | `0.974` |
| **Final alignment** | `0.971` |
| **Highest alignment** | `0.985` |
| **Average alignment** | `0.919` |

---

### Observation
1. At 90% rebels the first assumption was absolute chaos a few frames after the wake up frame.
2. I was quickly proven wrong by the high alignment scores being projected and the high average.
3. This caused me to investigate and I found that when all rebels were spinning together it created a global order of all being aligned in the form of coordinated spinning.

### Defined Phenomenon
> **Order from Dissent:** A phenomenon in active-matter simulations where a high concentration of non-conforming agents ("rebels") follow a shared rule of dissent, causing their collective deviation to synchronize into a stable, globally aligned state rather than disorder.
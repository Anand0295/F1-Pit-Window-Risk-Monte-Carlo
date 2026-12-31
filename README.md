# F1 Pit-Window Risk & Undercut Monte Carlo Simulator

## About Dataset

Calibrated from real 2025 Formula 1 lap-time variance (`data/f1_laps_raw.csv`), this simulator runs stochastic Monte Carlo rollouts modeling **Safety Car probability**, **pit-stop time variation**, **fresh-tyre pace gains**, and **traffic re-entry gaps**.

## Dataset Features

- **lap_time, compound, stint, life:** Used to calibrate pace variance and stint lengths.

## Potential Applications

- Quantifying undercut success probability and P95 downside risk under race uncertainty.

## Learning Objectives

- Implement stochastic race strategy simulation in NumPy & Streamlit.

## Dataset Characteristics

- **Rows:** 13,491 real 2025 F1 laps
- **Domain:** Stochastic Race Strategy Simulation

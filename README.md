# IoT in Healthcare and Agriculture: Data Analytics Demos

Two small Python demos based on the research paper
**"Advances in IoT: Transforming Healthcare and Agriculture through Data Analytics"**.
Sensor data is simulated, so no hardware is needed and only standard Python is used.

| File | Domain | What it does |
|------|--------|--------------|
| heart_rate_anomaly.py | Healthcare | Reads simulated wearable heart-rate data and raises alerts for abnormal readings (z-score + safe range 50-120 bpm) |
| smart_irrigation.py | Agriculture | Reads soil-moisture and temperature for each field and decides how much water to give, compared with a fixed schedule |

## Run
    python heart_rate_anomaly.py
    python smart_irrigation.py

## How it works
1. **Sensor** (simulated) -> 2. **Data analytics** (z-score / rules) -> 3. **Decision or alert**

Tools: Python (random, statistics)

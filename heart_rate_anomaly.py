"""IoT Healthcare demo: detect abnormal heart-rate readings from a wearable sensor.
Data is simulated, so no hardware is needed."""
import random
import statistics

random.seed(42)  # same result every run


def read_sensor(n=60):
    """Simulate one heart-rate reading per minute (normal ~72 bpm) with a few spikes."""
    data = [round(random.gauss(72, 4)) for _ in range(n)]
    data[15], data[33], data[48] = 125, 38, 140  # injected abnormal readings
    return data


def find_anomalies(data, z_limit=2.5):
    """Flag readings far from the average (z-score) or outside the safe 50-120 bpm range."""
    mean, sd = statistics.mean(data), statistics.stdev(data)
    result = []
    for minute, bpm in enumerate(data):
        z = (bpm - mean) / sd
        if abs(z) > z_limit or bpm < 50 or bpm > 120:
            result.append((minute, bpm, round(z, 1)))
    return result


if __name__ == "__main__":
    readings = read_sensor()
    print(f"Readings: {len(readings)} | average: {statistics.mean(readings):.1f} bpm")
    for minute, bpm, z in find_anomalies(readings):
        print(f"ALERT minute {minute}: {bpm} bpm (z-score {z})")

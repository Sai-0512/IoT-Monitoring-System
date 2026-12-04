"""IoT Agriculture demo: precision irrigation using soil-moisture sensors.
Data is simulated, so no hardware is needed."""
import random

random.seed(7)  # same result every run

DRY_LIMIT = 35  # irrigate below this soil moisture (%)
HOT_LIMIT = 35  # above this temperature (C) the crop needs more water


def read_sensors(n_fields=6):
    """Simulate soil moisture (%) and temperature (C) for each field."""
    return [(f"Field {i + 1}", random.randint(15, 70), random.randint(22, 42))
            for i in range(n_fields)]


def decide(moisture, temp):
    """Return litres of water to give (0 means skip irrigation)."""
    if moisture >= DRY_LIMIT:
        return 0
    litres = (DRY_LIMIT - moisture) * 2          # drier soil -> more water
    return litres + 20 if temp > HOT_LIMIT else litres  # hot weather -> extra water


if __name__ == "__main__":
    fields = read_sensors()
    smart_total = fixed_total = 0
    for name, moisture, temp in fields:
        litres = decide(moisture, temp)
        smart_total += litres
        fixed_total += 100  # old method: 100 L for every field, every day
        action = f"water {litres} L" if litres else "skip (soil is wet enough)"
        print(f"{name}: moisture {moisture}%, temp {temp}C -> {action}")
    saved = fixed_total - smart_total
    print(f"\nSmart: {smart_total} L | Fixed schedule: {fixed_total} L | Water saved: {saved} L")

import random

def generate_scenario():
    return {
        "weather": random.choice(["Clear", "Rain", "Thunderstorm", "Heatwave"]),
        "temp": random.randint(25, 48),
        "aqi": random.randint(1, 5)
    }

def evolve_scenario(s):
    s["temp"] += random.randint(-2, 4)
    s["aqi"] = max(1, min(5, s["aqi"] + random.choice([-1, 0, 1])))

    if s["temp"] > 44:
        s["weather"] = "Heatwave"
    if s["aqi"] >= 5:
        s["weather"] = "Pollution Spike"
    if random.random() > 0.7:
        s["weather"] = "Thunderstorm"

    return s
import random

def get_weather(city):
    return {
        "main": {"temp": random.randint(25, 48)},
        "weather": [{"main": random.choice(["Clear", "Rain", "Thunderstorm"])}]
    }

def get_aqi(lat, lon):
    return random.randint(1, 5)

def calculate_risk(temp, weather, aqi):
    risk = 0

    if temp > 40:
        risk += 40
    if weather.lower() in ["rain", "thunderstorm"]:
        risk += 30
    if aqi >= 4:
        risk += 30

    return min(risk, 100)

def calculate_payout(weather, temp, income, aqi):
    score = 0

    if temp > 45:
        score += 1
    if weather.lower() in ["rain", "thunderstorm"]:
        score += 1
    if aqi >= 5:
        score += 1

    if score >= 2:
        return income * 3, "Extreme condition payout"
    elif score == 1:
        return income * 1.5, "Moderate payout"

    return 0, "Safe"

def simulation_story(weather, temp, aqi, risk, payout):
    story = []

    if temp > 42:
        story.append("🔥 Heatwave stress detected")
    if weather.lower() in ["rain", "thunderstorm"]:
        story.append("🌧 Severe weather disruption")
    if aqi >= 4:
        story.append("🌫 Air pollution risk high")
    if payout > 0:
        story.append("💸 Insurance payout triggered")

    return " | ".join(story) if story else "🟢 Safe working conditions"

def disaster_level(risk):
    if risk < 30:
        return "🟢 Safe Zone"
    elif risk < 60:
        return "🟡 Moderate Risk Zone"
    else:
        return "🔴 Critical Disaster Zone"
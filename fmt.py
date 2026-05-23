import json
import sys

data = json.load(sys.stdin)
c = data["current"]

ICONS = {
    "Sunny": "☀️", "Clear": "🌙", "Partly cloudy": "⛅", "Cloudy": "☁️",
    "Overcast": "☁️", "Mist": "🌫️", "Fog": "🌫️", "Freezing fog": "🌫️",
    "Patchy rain possible": "🌦️", "Light rain": "🌧️", "Moderate rain": "🌧️",
    "Heavy rain": "🌧️", "Light drizzle": "🌦️", "Freezing drizzle": "🌧️",
    "Light sleet": "🌨️", "Moderate or heavy sleet": "🌨️",
    "Patchy snow possible": "🌨️", "Light snow": "❄️", "Moderate snow": "❄️",
    "Heavy snow": "❄️", "Blizzard": "❄️", "Thundery outbreaks possible": "⛈️",
    "Patchy light rain with thunder": "⛈️", "Moderate or heavy rain with thunder": "⛈️",
}

def icon(desc):
    for k, v in ICONS.items():
        if k.lower() in desc.lower():
            return v
    return "🌡️"

lines = [
    f"╔══════════════════════════════════════╗",
    f"║       Lisbon Weather Report          ║",
    f"╠══════════════════════════════════════╣",
    f"║  {icon(c['desc'])} {c['desc']:<34}║",
    f"║  🌡️  {c['temp_c']}°C  (feels like {c['feels_like_c']}°C)       ║",
    f"║  💧 Humidity: {c['humidity_pct']}%                      ║",
    f"║  💨 Wind: {c['wind_kmph']} km/h {c['wind_dir']}               ║",
    f"║  👁️  Visibility: {c['visibility_km']} km                  ║",
    f"║  ☀️  UV Index: {c['uv_index']}                         ║",
    f"╠══════════════════════════════════════╣",
    f"║  Forecast                            ║",
    f"╠══════════════════════════════════════╣",
]

for day in data.get("forecast", []):
    lines.append(f"║  📅 {day['date']}  {day['min_c']}°C – {day['max_c']}°C              ║")
    lines.append(f"║     🌅 {day['sunrise']}  🌇 {day['sunset']}              ║")
    for p in day.get("periods", []):
        rain = f"🌧️{p['rain_pct']}%" if p['rain_pct'] > 0 else "   "
        lines.append(f"║    {p['label']:<8} {p['temp_c']}°C  {p['desc'][:14]:<14} {rain} ║")
    lines.append(f"║                                      ║")

lines.append(f"╚══════════════════════════════════════╝")
print("\n".join(lines))

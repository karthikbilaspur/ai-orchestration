def get_weather(city: str) -> dict[str, str | int]:
    city = (city or "Bengaluru").strip()
    # DEMO / fallback - replace with OpenWeather API call using OPENWEATHER_API_KEY
    return {"city": city, "temp_c": 28, "condition": "Partly cloudy (demo)", "humidity": 62, "source": "demo"}

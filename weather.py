
import requests

def get_weather(city):

    geo_url = "https://geocoding-api.open-meteo.com/v1/search"

    geo_params = {
        "name": city,
        "count": 1,
        "language": "en",
        "format": "json"
    }

    try:
        response = requests.get(
            geo_url, params=geo_params, timeout=10
        )
        response.raise_for_status()
        location_data = response.json()

        if "results" not in location_data:
            print("\nCity not found!")
            return

        location = location_data["results"][0]

        latitude = location["latitude"]
        longitude = location["longitude"]

        weather_url = "https://api.open-meteo.com/v1/forecast"

        weather_params = {
            "latitude": latitude,
            "longitude": longitude,
            "current": "temperature_2m,relative_humidity_2m,wind_speed_10m,weather_code"
        }

        weather_response = requests.get(
            weather_url, params=weather_params, timeout=10
        )
        weather_response.raise_for_status()

        weather_data = weather_response.json()
        current = weather_data["current"]

        weather_codes = {
            0: "Clear sky",
            1: "Mainly clear",
            2: "Partly cloudy",
            3: "Overcast",
            45: "Fog",
            48: "Fog",
            51: "Light drizzle",
            53: "Moderate drizzle",
            55: "Dense drizzle",
            61: "Slight rain",
            63: "Moderate rain",
            65: "Heavy rain",
            71: "Snowfall",
            73: "Snowfall",
            75: "Heavy snowfall",
            80: "Rain showers",
            95: "Thunderstorm"
        }

        condition = weather_codes.get(
            current["weather_code"], "Unknown conditions"
        )

        print("\n========== WEATHER REPORT ==========")
        print("City:", location["name"])
        print("Country:", location.get("country", "Unknown"))
        print("Temperature:", current["temperature_2m"], "°C")
        print("Humidity:", current["relative_humidity_2m"], "%")
        print("Wind Speed:", current["wind_speed_10m"], "km/h")
        print("Condition:", condition)
        print("====================================")

    except requests.exceptions.RequestException as error:
        print("\nNetwork or API error:", error)


while True:

    print("\n========== WEATHER APPLICATION ==========")
    print("1. Check Weather")
    print("2. Exit")

    choice = input("\nChoose an option: ")

    if choice == "1":
        city = input("\nEnter city name: ")
        get_weather(city)

    elif choice == "2":
        print("\nThank you for using Weather App!")
        break

    else:
        print("\nInvalid choice! Please try again.")

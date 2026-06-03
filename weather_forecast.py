import requests


def get_weather_forecast():
    points_url = "https://api.weather.gov/points/40.1934,-85.3864"
    headers = {"User-Agent": "(myweatherapp.com, contact@example.com)"}

    try:
        response = requests.get(points_url, headers=headers)
        response.raise_for_status()
        points_data = response.json()

        forecast_url = points_data["properties"]["forecast"]

        forecast_response = requests.get(forecast_url, headers=headers)
        forecast_response.raise_for_status()
        forecast_data = forecast_response.json()

        periods = forecast_data["properties"]["periods"]

        print("-" * 50)
        print(f"Muncie 7-Day Forecast ({len(periods)} periods):")
        print("-" * 50)

        for period in periods:
            name = period.get("name")
            temperature = period.get("temperature")
            temperature_unit = period.get("temperatureUnit", "F")
            detailed_forecast = period.get("detailedForecast")

            print(f"Name: {name}")
            print(f"Temperature: {temperature}°{temperature_unit}")
            print(f"Detailed Forecast: {detailed_forecast}")
            print("-" * 50)

    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")
    except KeyError as e:
        print(f"Key Error: {e}")


if __name__ == "__main__":
    get_weather_forecast()
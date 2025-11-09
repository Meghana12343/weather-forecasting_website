import requests

def get_weather(city):
    api_key = "YOUR_API_KEY"  # Replace with your actual OpenWeatherMap API key
    base_url = "https://api.openweathermap.org/data/2.5/weather"
    
    params = {
        "q": city,
        "appid": api_key,
        "units": "metric"
    }

    response = requests.get(base_url, params=params)
    data = response.json()

    if data["cod"] == 200:
        print(f"\n🌦️  Weather Forecast for {city.title()} 🌦️")
        print(f"Temperature: {data['main']['temp']}°C")
        print(f"Humidity: {data['main']['humidity']}%")
        print(f"Weather: {data['weather'][0]['description'].title()}")
    else:
        print("❌ City not found! Please check the name.")

# Example usage
get_weather("London")

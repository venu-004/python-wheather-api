import requests

def get_weather(city):
    url = f"https://wttr.in/{city}?format=j1"

    try:
        response = requests.get(url)
        data = response.json()

        current = data["current_condition"][0]

        temp = current["temp_C"]
        feels_like = current["FeelsLikeC"]
        humidity = current["humidity"]
        desc = current["weatherDesc"][0]["value"]

        print("\n--- Weather Report ---")
        print(f"City: {city}")
        print(f"Temperature: {temp}°C")
        print(f"Feels Like: {feels_like}°C")
        print(f"Humidity: {humidity}%")
        print(f"Condition: {desc}")

    except Exception as e:
        print("Error fetching data:", e)

while True:
    city = input("\nEnter city name (or 'exit'): ")

    if city.lower() == "exit":
        print("Goodbye!")
        break

    get_weather(city)

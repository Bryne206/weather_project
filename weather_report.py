import requests
import os

# Path to log file
LOG_FILE = os.path.expanduser("~/myproject/logs/weather.log")

def fetch_weather():
    try:
        # Get weather for Accra (change city if needed)
        url = "https://wttr.in/Accra?format=3"  
        response = requests.get(url)
        weather = response.text.strip()

        # Create folder if it doesn't exist
        os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)

        # Save weather to file
        with open(LOG_FILE, "w") as file:
            file.write(weather)

        print("Weather updated:", weather)
    except Exception as e:
        print("Error fetching weather:", e)

if __name__ == "__main__":
    fetch_weather()

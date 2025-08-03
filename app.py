from flask import Flask, render_template
import os
import requests

app = Flask(__name__)

# Path to weather log file
LOG_FILE = os.path.expanduser("~/myproject/logs/weather.log")

# Function to get your city name
def get_city_name():
    try:
        # Use IP geolocation API (free)
        response = requests.get("https://ipinfo.io/json")
        if response.status_code == 200:
            data = response.json()
            return data.get("city", "Unknown Location")
    except:
        pass
    return "Unknown Location"

@app.route("/")
def home():
    city = get_city_name()
    weather_report = "Weather report: not found"

    if os.path.exists(LOG_FILE):
        with open(LOG_FILE, "r") as file:
            weather_report = file.read().strip()

    return render_template("index.html", city=city, weather=weather_report)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)



from flask import Flask, render_template_string
import os

app = Flask(__name__)

LOG_PATH = os.path.expanduser("~/myproject/logs/weather.log")

@app.route("/")
def show_weather():
    if os.path.exists(LOG_PATH):
        with open(LOG_PATH, "r") as file:
            log_content = file.read()
    else:
        log_content = "No weather data found. Please run the weather_report.sh script."

    html_template = """
    <html>
    <head>
        <title>Weather Report</title>
        <style>
            body { font-family: Arial, sans-serif; background: #f0f0f0; padding: 20px; }
            pre { background: white; padding: 10px; border-radius: 8px; }
        </style>
    </head>
    <body>
        <h1>Weather Report</h1>
        <pre>{{ log_content }}</pre>
    </body>
    </html>
    """
    return render_template_string(html_template, log_content=log_content)

import webbrowser
import threading
import time

if __name__ == "__main__":
    # Delay browser opening until server starts
    def open_browser():
        time.sleep(1)  # Give Flask a moment to start
        webbrowser.open("http://127.0.0.1:5000")

    threading.Thread(target=open_browser).start()
    app.run(host="127.0.0.1", port=5000)


# Weather Reporting Service 🌦️

## **Description**
This project is a **Weather Reporting Service** that:
- Fetches live weather data for a specified city using `curl` and `wttr.in`.
- Saves the weather data to a log file.
- Serves the log in a **local browser** using a Flask web server.
- Can be run by **double-clicking** the desktop icon, no terminal required.

This version runs **locally** on your computer and does **not** require internet hosting (no DigitalOcean droplet).  
It is designed so you can **share it on a USB stick** or upload it to GitHub.

---

## **Skills Used**
- **Scripting (Week 6):**
  - Bash scripting for fetching weather data and logging.
- **Containers (Week 7)** *(Modified)*:
  - Replaced NGINX container with Flask for local hosting.
- **Automation (Week 4):**
  - Script can be run periodically using `cron` if desired.
- **Cloud (Week 7)** *(Skipped)*:
  - No cloud hosting. Runs locally for portability.

---

## **Deliverables**
- **Script:** `~/myproject/scripts/weather_report.sh`
- **Documentation:** `~/myproject/docs/project_readme.md` (this file)
- **Screenshots:**
  - Output from:  
    ```bash
    cat ~/myproject/logs/weather.log
    ```
  - Web page served locally in browser:  
    ```
    http://127.0.0.1:5000
    ```
- **Optional:** Email weather updates using `mailutils`.

---

## **Project Structure**

myproject/
│
├── scripts/
│ └── weather_report.sh # Bash script to fetch and log weather
│
├── app/
│ └── app.py # Flask server to display logs
│
├── logs/
│ └── weather.log # Saved weather data
│
├── docs/
│ └── project_readme.md # This documentation
│
└── weather.desktop # Double-clickable launcher


---

# **Installation & Setup**
1. **Install required packages**
   ```bash
   sudo apt update
   sudo apt install curl python3 python3-pip
   pip3 install flask

#Make scripts executable
chmod +x ~/myproject/scripts/weather_report.sh

#Create desktop launcher
File: ~/myproject/weather.desktop

[Desktop Entry]
Name=Weather Report
Exec=sh -c "~/myproject/scripts/weather_report.sh && python3 ~/myproject/app/app.py"
Type=Application
Terminal=true

#Make it executable:
chmod +x ~/myproject/weather.desktop

#Usage
Double-click the weather.desktop icon
OR

#Run manually:
~/myproject/scripts/weather_report.sh
python3 ~/myproject/app/app.py

#Open browser and visit:
http://127.0.0.1:5000

#Automation with Cron (Optional)
#Open cron editor:
crontab -e
0 * * * * ~/myproject/scripts/weather_report.sh


#Example Output
# *Log File (weather.log)
Weather report for Kumasi
-------------------------
Weather: ☀️  Clear
Temperature: 28°C
Wind: 7 km/h

#Credits
*wttr.in for weather data.
*Flask for local hosting.


#Checkout docs dor Screenshots

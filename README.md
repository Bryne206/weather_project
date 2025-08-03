# Weather Reporting Service 🌦️

## **Description**

This project is a **Weather Reporting Service** that:

- Fetches live weather data for a specified city using `curl` and **wttr.in**.
- Saves the weather data to a log file.
- Serves the log in a **local browser** using a **Flask** web server.
- Can be run by **double-clicking** a desktop icon — no terminal required.

This version runs **locally** on your computer and does **not** require internet hosting (no DigitalOcean droplet).  
It’s designed for **portability**, so you can **share it via USB** or upload it to **GitHub**.

---

## **Skills Used**

- **Scripting (Week 6):**
  - Bash scripting for fetching weather data and logging.
- **Containers (Week 7)** _(Modified)_:
  - Replaced NGINX container with Flask for local hosting.
- **Automation (Week 4):**
  - Optional: Schedule periodic updates using `cron`.
- **Cloud (Week 7)** _(Skipped)_:
  - Runs locally — no cloud hosting required.

---

## **Deliverables**

- **Script:** `~/myproject/scripts/weather_report.sh`
- **Documentation:** `~/myproject/docs/project_readme.md`
- **Screenshots:**
  - Output from:
    ```bash
    cat ~/myproject/logs/weather.log
    ```
  - Local web view:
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

## **Installation & Setup**

### 1️⃣ Install Required Packages

```bash
sudo apt update
sudo apt install curl python3 python3-pip
pip3 install flask

##Make the Script Executable
chmod +x ~/myproject/scripts/weather_report.sh

#Create the file: ~/myproject/weather.desktop
[Desktop Entry]
Name=Weather Report
Exec=sh -c "~/myproject/scripts/weather_report.sh && python3 ~/myproject/app/app.py"
Type=Application
Terminal=true


#Make it executable:
chmod +x ~/myproject/weather.desktop

#How to Run After Downloading from GitHub (Ubuntu)
--Clone the Repository
--Open your terminal and run
git clone https://github.com/Bryne206/weather_project.git
cd weather_project

#Install Dependencies
sudo apt update
sudo apt install curl python3 python3-pip
pip3 install flask

#Make Scripts Executable
chmod +x scripts/weather_report.sh
chmod +x weather.desktop

#Run the Service
--Option 1: Double‑click weather.desktop
--Option 2: Run manually from terminal:

./scripts/weather_report.sh
python3 app/app.py

#View in Browser

http://127.0.0.1:5000


#Automation with Cron (Optional)
Open cron editor:

crontab -e (Run every hour:)

0 * * * * ~/myproject/scripts/weather_report.sh

#Example Output

Log File (weather.log)

Weather report for Kumasi
-------------------------
Weather: ☀️  Clear
Temperature: 28°C
Wind: 7 km/h

#Credits
wttr.in — for weather data
Flask — for local hosting

#📄 Check /docs for screenshots.
```

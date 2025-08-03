#!/bin/bash
# Weather Reporting Script
# Author: Group 10
# Date: 3rd august 2025

# Location to save logs
LOG_DIR="$HOME/myproject/logs"
LOG_FILE="$LOG_DIR/weather.log"

# Create logs directory if it doesn't exist
mkdir -p "$LOG_DIR"

# Fetch weather data for Accra (Change city if needed)
echo "Fetching weather for Accra..."
WEATHER=$(curl -s wttr.in/Accra?format=3)

# Append to log file
echo "$(date): $WEATHER" >> "$LOG_FILE"

# Show the result on the terminal
echo "Current Weather: $WEATHER"
echo "Saved to $LOG_FILE"
# Email the weather log
mail -s "Daily Weather Update" your-email@example.com < ~/myproject/logs/weather.log


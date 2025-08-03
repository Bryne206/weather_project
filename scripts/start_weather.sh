#!/bin/bash
cd ~/myproject

# Set Flask app
export FLASK_APP=app.py   # <-- make sure this is your Flask file name

# Run Flask
python3 -m flask run --host=127.0.0.1 --port=8080 &
sleep 3

# Open in Firefox
firefox http://127.0.0.1:8080


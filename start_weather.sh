#!/bin/bash
sudo docker run -d -p 8080:8080 weather-app
xdg-open http://127.0.0.1:8080

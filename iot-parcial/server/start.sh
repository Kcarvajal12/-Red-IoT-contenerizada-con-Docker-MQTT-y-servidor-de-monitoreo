#!/bin/sh

mosquitto -c /mosquitto/config/mosquitto.conf &

sleep 3

python3 -u /app/subscriber.py
import paho.mqtt.client as mqtt
import random
import time
import json

BROKER = "iot-server"
PORT = 1883
TOPIC = "iot/sensor3"

client = mqtt.Client()

while True:
    try:
        print("Intentando conectar al broker MQTT...")
        client.connect(BROKER, PORT, 60)
        print("Sensor de luz conectado.")
        break
    except Exception as e:
        print(f"Broker no disponible todavía: {e}")
        time.sleep(3)

client.loop_start()

while True:
    luz = random.randint(100, 1000)

    mensaje = {
        "sensor": "luz",
        "valor": luz,
        "unidad": "lux"
    }

    payload = json.dumps(mensaje)

    client.publish(TOPIC, payload)

    print(f"{TOPIC} | {payload}")

    time.sleep(random.randint(3, 10))
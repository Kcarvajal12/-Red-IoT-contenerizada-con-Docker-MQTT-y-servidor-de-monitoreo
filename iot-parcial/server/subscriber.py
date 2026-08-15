import paho.mqtt.client as mqtt
from datetime import datetime

BROKER = "localhost"
PORT = 1883
TOPIC = "iot/#"

def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("Servidor conectado al broker MQTT")
        client.subscribe(TOPIC)
        print(f"Suscrito a: {TOPIC}")
    else:
        print(f"Error de conexión. Código: {rc}")

def on_message(client, userdata, msg):
    fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    mensaje = msg.payload.decode()

    print(f"{fecha} | {msg.topic} | {mensaje}")

client = mqtt.Client()

client.on_connect = on_connect
client.on_message = on_message

client.connect(BROKER, PORT, 60)

print("Esperando mensajes de los sensores...")

client.loop_forever()
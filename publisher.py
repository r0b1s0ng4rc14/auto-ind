import json
import time
import paho.mqtt.client as mqtt

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.connect("localhost", 1883)

while True:
    with open("sensor.json") as f:
        dados = json.load(f)

    client.publish("industria/sensores", json.dumps(dados))

    print(dados)

    time.sleep(2)
import paho.mqtt.client as mqtt
import time
import json
import random
import requests

BROKER = "broker.hivemq.com"
PORT = 8000
TOPIC = "senai/sensores"

# ThingSpeak
API_KEY = "OVON07YTHBUL5UCZ"

client = mqtt.Client(transport="websockets")
client.ws_set_options(path="/mqtt")
client.connect(BROKER, PORT, 60)
client.loop_start()

def gerar_dados():
    return {
        "temperatura": round(random.uniform(20, 35), 2),
        "umidade": round(random.uniform(40, 80), 2),
        "pressao": round(random.uniform(950, 1050), 2),
        "umidade_solo": round(random.uniform(10, 60), 2),
        "co2": round(random.uniform(300, 800), 2)
    }

def enviar_thingspeak(dados):
    url = f"https://api.thingspeak.com/update?api_key={API_KEY}"
    url += f"&field1={dados['temperatura']}"
    url += f"&field2={dados['umidade']}"
    url += f"&field3={dados['pressao']}"
    url += f"&field4={dados['umidade_solo']}"
    url += f"&field5={dados['co2']}"
    
    requests.get(url)

while True:
    dados = gerar_dados()
    payload = json.dumps(dados)

    client.publish(TOPIC, payload)
    print("Enviado:", payload)

    enviar_thingspeak(dados)

    time.sleep(15)
from flask import Flask, jsonify
from flask_cors import CORS
import paho.mqtt.client as mqtt
import json
import threading

app = Flask(__name__)
CORS(app)

BROKER = "broker.hivemq.com"
TOPIC = "senai/sensores"

dados_atuais = {}

def on_message(client, userdata, msg):
    global dados_atuais
    payload = msg.payload.decode()
    dados_atuais = json.loads(payload)
    print("Recebido:", dados_atuais)

def mqtt_thread():
    client = mqtt.Client(transport="websockets")
    client.ws_set_options(path="/mqtt")  
    client.connect(BROKER, 8000, 60)
    client.on_message = on_message
    client.subscribe(TOPIC)
    client.loop_forever()

@app.route("/dados")
def dados():
    return jsonify(dados_atuais)

if __name__ == "__main__":
    t = threading.Thread(target=mqtt_thread)
    t.daemon = True
    t.start()
    
    app.run(port=5000)
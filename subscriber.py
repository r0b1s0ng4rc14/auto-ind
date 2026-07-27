
# import json
# import paho.mqtt.client as mqtt

import json
import paho.mqtt.client as mqtt
from colorama import Fore, Style, init

# Inicializa o Colorama
init(autoreset=True)


def status_valor(valor, limite, unidade=""):
    """Retorna o valor colorido de acordo com o limite."""
    if valor > limite:
        return f"{Fore.RED}{valor} {unidade} [ALARME]{Style.RESET_ALL}"
    return f"{Fore.GREEN}{valor} {unidade} [OK]{Style.RESET_ALL}"


def status_motor(motor):
    """Retorna o status do motor colorido."""
    if motor:
        return f"{Fore.GREEN}Ligado [OK]{Style.RESET_ALL}"
    return f"{Fore.RED}Desligado [ALARME]{Style.RESET_ALL}"


def on_message(client, userdata, msg):
    dados = json.loads(msg.payload.decode())

    print("\n==============================")
    print("    STATUS DA MÁQUINA")
    print("==============================")

    print(f"🌡 Temperatura : {status_valor(dados['temperatura'], 60, '°C')}")
    print(f"⚙ Pressão     : {status_valor(dados['pressao'], 200, 'bar')}")
    print(f"🔄 RPM         : {status_valor(dados['rpm'], 1600)}")
    print(f"🔌 Motor       : {status_motor(dados['motor'])}")

    print("==============================")


client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.on_message = on_message

print("Conectando ao broker MQTT...")
client.connect("localhost", 1883)

client.subscribe("industria/sensores")
print("Inscrito no tópico: industria/sensores")
print("Aguardando mensagens...\n")

client.loop_forever()
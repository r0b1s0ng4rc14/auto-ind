# Automação industrial

## Estudo

### Pré-requisito 
Python >= 3.10\
Docker >= 27\
Docker Compose >=1.9\


### Como preparar o ambinte.
Crie seu ambiente virtual para não atrapalhar outros projetos.
```
 python3 -m venv .venv
```
Agora ative seu ambinte
Windows (CMD)
```
.venv\Scripts\activate.bat
```
Windows (PowerShell)
```
.venv\Scripts\Activate.ps1
```
Linux
```
source .venv/bin/activate
```

### Instalando dependências
```
pip install -r requirements
```

### Subindo o Docker compose (MQTT)
```
docker-compose up -d
```

## Simulando sensores

O arquivo sensor.json simula um conjunto de dados de um microcontrolador.
A ideia é alterar na mão alguns dados para que caia na condição verde Normal e vermelho Alerta.

Utilizado o MQTT que é um protocolo de mensagens leve voltado para IoT, fazendo o papel de Broker, publisher e subscriber.
Subindo o MQTT o sistema esta pronto para rodar.

O papel do Subscriber é consumir o Broker de mensagens e alertar conforme as regras definidas.
O papel do Publisher é ler os dados contidos no sensor.json e enviar para o Broker.

### Subindo o subscriber
```
python3 subscriber.py
```
Exemplo:
```
==============================
    STATUS DA MÁQUINA
==============================
🌡 Temperatura : 60 °C [OK]
⚙ Pressão     : 135 bar [OK]
🔄 RPM         : 1450  [OK]
🔌 Motor       : Ligado [OK]
==============================
```

### Subindo o publisher
```
python3 publisher.py
```

Exemplo:
```
{'temperatura': 60, 'pressao': 135, 'rpm': 1450, 'motor': True}
```

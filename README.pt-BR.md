# Voice-Controlled Robot

<a href="https://www.python.org#gh-dark-mode-only"><img src="https://img.shields.io/badge/Python-3-0D1117?style=for-the-badge&logo=python&logoColor=FFD43B&labelColor=0D1117" alt="Python"></a><a href="https://www.python.org#gh-light-mode-only"><img src="https://img.shields.io/badge/Python-3-FFFFFF?style=for-the-badge&logo=python&logoColor=3776AB&labelColor=FFFFFF" alt="Python"></a>
<a href="https://www.arduino.cc#gh-dark-mode-only"><img src="https://img.shields.io/badge/C%2B%2B-Arduino-0D1117?style=for-the-badge&logo=cplusplus&logoColor=659AD2&labelColor=0D1117" alt="C++"></a><a href="https://www.arduino.cc#gh-light-mode-only"><img src="https://img.shields.io/badge/C%2B%2B-Arduino-FFFFFF?style=for-the-badge&logo=cplusplus&logoColor=00599C&labelColor=FFFFFF" alt="C++"></a>
<a href="https://docs.arduino.cc/hardware/uno-rev3/#gh-dark-mode-only"><img src="https://img.shields.io/badge/Arduino-Uno-0D1117?style=for-the-badge&logo=arduino&logoColor=00979D&labelColor=0D1117" alt="Arduino"></a><a href="https://docs.arduino.cc/hardware/uno-rev3/#gh-light-mode-only"><img src="https://img.shields.io/badge/Arduino-Uno-FFFFFF?style=for-the-badge&logo=arduino&logoColor=00878F&labelColor=FFFFFF" alt="Arduino"></a>
<a href="https://platformio.org#gh-dark-mode-only"><img src="https://img.shields.io/badge/PlatformIO-0D1117?style=for-the-badge&logo=platformio&logoColor=F5822A&labelColor=0D1117" alt="PlatformIO"></a><a href="https://platformio.org#gh-light-mode-only"><img src="https://img.shields.io/badge/PlatformIO-FFFFFF?style=for-the-badge&logo=platformio&logoColor=F5822A&labelColor=FFFFFF" alt="PlatformIO"></a>
<a href="https://alphacephei.com/vosk/#gh-dark-mode-only"><img src="https://img.shields.io/badge/Vosk-offline-0D1117?style=for-the-badge&logoColor=FFFFFF&labelColor=0D1117" alt="Vosk"></a><a href="https://alphacephei.com/vosk/#gh-light-mode-only"><img src="https://img.shields.io/badge/Vosk-offline-FFFFFF?style=for-the-badge&logoColor=000000&labelColor=FFFFFF" alt="Vosk"></a>

[English](README.md) · **Português**

Um carrinho que anda conforme você fala com ele. Você diz "frente", "vire
à direita" ou "pare" no microfone do computador, o PC entende o que foi
dito e manda a ordem para um Arduino, que liga os motores.

O reconhecimento de voz roda todo no próprio computador, sem internet e
sem API paga. O PC só transforma a fala em uma letra (`F`, `B`, `L`, `R`
ou `S`) e envia pela USB. Do lado do Arduino, o código é simples de
propósito: lê a letra, troca de estado e aciona a ponte H.

```
microfone → Vosk (PC) → comando → serial USB → Arduino → ponte H → motores
```

## Para que serve cada parte

| Tecnologia | Onde entra |
|------------|-----------|
| **Python** | Programa do PC: captura o áudio, interpreta a fala e envia os comandos |
| **Vosk** | Transforma a fala em texto, offline, com um modelo pequeno em português |
| **sounddevice** | Lê o microfone em blocos de áudio de 16 kHz |
| **pyserial** | Conversa com o Arduino pela porta serial (9600 baud) |
| **C++ (Arduino)** | Firmware: leitura da serial, máquina de estados e controle dos motores |
| **Arduino Uno** | Placa que recebe os comandos e comanda a ponte H |
| **PlatformIO** | Compila e grava o firmware na placa pelo terminal |

## Comandos

| O que você fala | Letra enviada | O robô |
|-----------------|---------------|--------|
| "frente", "para frente", "vá para frente" | `F` | anda para frente |
| "trás", "para trás", "vá para trás" | `B` | dá ré |
| "esquerda", "vire à esquerda" | `L` | gira para a esquerda |
| "direita", "vire à direita" | `R` | gira para a direita |
| "pare" | `S` | para |

Quando você fecha o programa, ele manda um `S` antes de sair, para o
robô não ficar andando sozinho.

## Estrutura

```
voice-controlled-robot/
├── firmware/
│   ├── receiver/                   # Arduino do robô
│   │   ├── include/
│   │   │   ├── motor_control.h
│   │   │   └── state_machine.h
│   │   ├── src/
│   │   │   ├── main.cpp            # lê a serial e escolhe o estado
│   │   │   ├── motor_control.cpp   # liga e desliga IN1..IN4 da ponte H
│   │   │   └── state_machine.cpp   # só mexe nos motores quando o estado muda
│   │   └── platformio.ini
│   └── transmitter/                # Arduino de teste: confere e ecoa os comandos
│       ├── src/main.cpp
│       └── platformio.ini
└── software/
    └── speech_recognition/
        ├── requirements.txt
        ├── models/                 # modelo do Vosk (baixado à parte)
        └── src/
            ├── microphone_stream.py  # ponto de entrada
            ├── vosk_recognizer.py    # carrega o modelo e reconhece a fala
            ├── command_parser.py     # texto → comando
            └── arduino_serial.py     # comando → letra na serial
```

## Ligação da ponte H

| Arduino | Ponte H |
|---------|---------|
| D11 | IN1 (motor A) |
| D10 | IN2 (motor A) |
| D6  | IN3 (motor B) |
| D5  | IN4 (motor B) |

Lembre de ligar o GND do Arduino no GND da ponte H. Os motores devem ter
a própria alimentação, não a do Arduino.

## Pré-requisitos

- [PlatformIO Core](https://docs.platformio.org/page/core/installation.html) (o comando `pio`) ou a extensão PlatformIO do VS Code
- Python 3
- Um microfone
- No Linux, permissão na porta serial (grupo `dialout` ou as regras udev do PlatformIO)

## Como compilar e rodar

### 1. Firmware

A porta está configurada como `/dev/ttyACM0`. Se a sua for outra, troque
o `upload_port` no `platformio.ini`.

```bash
cd firmware/receiver
pio run -t upload           # compila e grava na placa
pio device monitor -b 9600  # opcional: abre o monitor serial
```

Dá para testar o robô antes de ligar o reconhecimento de voz: abra o
monitor serial e digite `F`, `B`, `L`, `R` ou `S`.

### 2. Reconhecimento de voz

```bash
cd software/speech_recognition
python -m venv .venv
.venv/bin/pip install -r requirements.txt
```

Baixe o modelo `vosk-model-small-pt-0.3` (uns 50 MB) em
<https://alphacephei.com/vosk/models> e extraia dentro de `models/`.
Deve ficar assim:

```
software/speech_recognition/models/vosk-model-small-pt-0.3/
```

Com o Arduino conectado, rode de dentro de `src/`, porque o caminho do
modelo é relativo a essa pasta:

```bash
cd src
../.venv/bin/python microphone_stream.py
```

Agora é só falar. Para encerrar, aperte **Enter**. Se o Arduino estiver
em outra porta, ajuste `PORT` em `src/arduino_serial.py`.

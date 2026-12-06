# Voice-Controlled Robot

<a href="https://www.python.org#gh-dark-mode-only"><img src="https://img.shields.io/badge/Python-3-0D1117?style=for-the-badge&logo=python&logoColor=FFD43B&labelColor=0D1117" alt="Python"></a><a href="https://www.python.org#gh-light-mode-only"><img src="https://img.shields.io/badge/Python-3-FFFFFF?style=for-the-badge&logo=python&logoColor=3776AB&labelColor=FFFFFF" alt="Python"></a>
<a href="https://www.arduino.cc#gh-dark-mode-only"><img src="https://img.shields.io/badge/C%2B%2B-Arduino-0D1117?style=for-the-badge&logo=cplusplus&logoColor=659AD2&labelColor=0D1117" alt="C++"></a><a href="https://www.arduino.cc#gh-light-mode-only"><img src="https://img.shields.io/badge/C%2B%2B-Arduino-FFFFFF?style=for-the-badge&logo=cplusplus&logoColor=00599C&labelColor=FFFFFF" alt="C++"></a>
<a href="https://docs.arduino.cc/hardware/uno-rev3/#gh-dark-mode-only"><img src="https://img.shields.io/badge/Arduino-Uno-0D1117?style=for-the-badge&logo=arduino&logoColor=00979D&labelColor=0D1117" alt="Arduino"></a><a href="https://docs.arduino.cc/hardware/uno-rev3/#gh-light-mode-only"><img src="https://img.shields.io/badge/Arduino-Uno-FFFFFF?style=for-the-badge&logo=arduino&logoColor=00878F&labelColor=FFFFFF" alt="Arduino"></a>
<a href="https://platformio.org#gh-dark-mode-only"><img src="https://img.shields.io/badge/PlatformIO-0D1117?style=for-the-badge&logo=platformio&logoColor=F5822A&labelColor=0D1117" alt="PlatformIO"></a><a href="https://platformio.org#gh-light-mode-only"><img src="https://img.shields.io/badge/PlatformIO-FFFFFF?style=for-the-badge&logo=platformio&logoColor=F5822A&labelColor=FFFFFF" alt="PlatformIO"></a>
<a href="https://alphacephei.com/vosk/#gh-dark-mode-only"><img src="https://img.shields.io/badge/Vosk-offline-0D1117?style=for-the-badge&logoColor=FFFFFF&labelColor=0D1117" alt="Vosk"></a><a href="https://alphacephei.com/vosk/#gh-light-mode-only"><img src="https://img.shields.io/badge/Vosk-offline-FFFFFF?style=for-the-badge&logoColor=000000&labelColor=FFFFFF" alt="Vosk"></a>

**English** · [Português](README.pt-BR.md)

A small robot car that moves when you talk to it. You say "frente"
(forward), "vire à direita" (turn right) or "pare" (stop) into your
computer's microphone, the PC figures out what you said and sends the
order to an Arduino, which drives the motors.

Speech recognition runs entirely on your own computer: no internet, no
paid API. The PC only turns speech into a single letter (`F`, `B`, `L`,
`R` or `S`) and sends it over USB. On the Arduino side the code is
deliberately simple: read the letter, switch state, drive the H-bridge.

```
microphone → Vosk (PC) → command → USB serial → Arduino → H-bridge → motors
```

## What each part is for

| Technology | Where it fits |
|------------|---------------|
| **Python** | PC program: captures audio, interprets speech and sends the commands |
| **Vosk** | Turns speech into text, offline, using a small Portuguese model |
| **sounddevice** | Reads the microphone in 16 kHz audio blocks |
| **pyserial** | Talks to the Arduino over the serial port (9600 baud) |
| **C++ (Arduino)** | Firmware: serial reading, state machine and motor control |
| **Arduino Uno** | Board that receives the commands and drives the H-bridge |
| **PlatformIO** | Builds and flashes the firmware from the terminal |

## Commands

The robot understands Portuguese, since that's the language of the
speech model.

| What you say | Meaning | Letter sent | The robot |
|--------------|---------|-------------|-----------|
| "frente", "para frente", "vá para frente" | forward | `F` | moves forward |
| "trás", "para trás", "vá para trás" | backward | `B` | backs up |
| "esquerda", "vire à esquerda" | (turn) left | `L` | turns left |
| "direita", "vire à direita" | (turn) right | `R` | turns right |
| "pare" | stop | `S` | stops |

When you close the program it sends an `S` before exiting, so the robot
doesn't keep driving on its own.

## Project structure

```
voice-controlled-robot/
├── firmware/
│   ├── receiver/                   # the robot's Arduino
│   │   ├── include/
│   │   │   ├── motor_control.h
│   │   │   └── state_machine.h
│   │   ├── src/
│   │   │   ├── main.cpp            # reads the serial port and picks the state
│   │   │   ├── motor_control.cpp   # switches the H-bridge IN1..IN4 pins
│   │   │   └── state_machine.cpp   # only touches the motors when the state changes
│   │   └── platformio.ini
│   └── transmitter/                # test Arduino: checks and echoes commands
│       ├── src/main.cpp
│       └── platformio.ini
└── software/
    └── speech_recognition/
        ├── requirements.txt
        ├── models/                 # Vosk model (downloaded separately)
        └── src/
            ├── microphone_stream.py  # entry point
            ├── vosk_recognizer.py    # loads the model and recognizes speech
            ├── command_parser.py     # text → command
            └── arduino_serial.py     # command → letter on the serial port
```

## H-bridge wiring

| Arduino | H-bridge |
|---------|----------|
| D11 | IN1 (motor A) |
| D10 | IN2 (motor A) |
| D6  | IN3 (motor B) |
| D5  | IN4 (motor B) |

Remember to connect the Arduino's GND to the H-bridge's GND. The motors
should have their own power supply, not the Arduino's.

## Prerequisites

- [PlatformIO Core](https://docs.platformio.org/page/core/installation.html) (the `pio` command) or the PlatformIO extension for VS Code
- Python 3
- A microphone
- On Linux, access to the serial port (`dialout` group or PlatformIO's udev rules)

## Build and run

### 1. Firmware

The port is set to `/dev/ttyACM0`. If yours is different, change
`upload_port` in `platformio.ini`.

```bash
cd firmware/receiver
pio run -t upload           # build and flash the board
pio device monitor -b 9600  # optional: open the serial monitor
```

You can test the robot before setting up speech recognition: open the
serial monitor and type `F`, `B`, `L`, `R` or `S`.

### 2. Speech recognition

```bash
cd software/speech_recognition
python -m venv .venv
.venv/bin/pip install -r requirements.txt
```

Download the `vosk-model-small-pt-0.3` model (about 50 MB) from
<https://alphacephei.com/vosk/models> and extract it into `models/`.
It should look like this:

```
software/speech_recognition/models/vosk-model-small-pt-0.3/
```

With the Arduino plugged in, run it from inside `src/`, because the model
path is relative to that folder:

```bash
cd src
../.venv/bin/python microphone_stream.py
```

Now just talk. Press **Enter** to quit. If the Arduino is on a different
port, change `PORT` in `src/arduino_serial.py`.

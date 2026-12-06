#include <Arduino.h>

bool isValidCommand(char command);

void setup() { Serial.begin(9600); }

void loop() {
    if (Serial.available() > 0) {
        char command = Serial.read();

        if (command == '\r' || command == '\n') {
            return;
        }

        if (isValidCommand(command)) {
            Serial.print("comando recebido: ");
            Serial.println(command);
        } else {
            Serial.println("comando invalido!");
        }
    }
}

bool isValidCommand(char command) {
    switch (command) {
    case 'F':
    case 'B':
    case 'L':
    case 'R':
    case 'S':
        return true;

    default:
        return false;
    }
}
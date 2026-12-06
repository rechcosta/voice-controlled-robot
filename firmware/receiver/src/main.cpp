#include "motor_control.h"
#include "state_machine.h"
#include <Arduino.h>

void setup() {
    Serial.begin(9600);
    motorSetup();
    stateMachineInit();
}

void loop() {
    if (Serial.available()) {
        char command = Serial.read();

        if (command == '\r' || command == '\n')
            return;

        switch (command) {
        case 'S':
            stateMachineUpdate(RobotState::STOP);
            break;
        case 'F':
            stateMachineUpdate(RobotState::FORWARD);
            break;
        case 'B':
            stateMachineUpdate(RobotState::BACKWARD);
            break;
        case 'L':
            stateMachineUpdate(RobotState::LEFT);
            break;
        case 'R':
            stateMachineUpdate(RobotState::RIGHT);
            break;
        default:
            break;
        }
    }
}

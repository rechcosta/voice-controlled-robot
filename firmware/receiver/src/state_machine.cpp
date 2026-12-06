#include "state_machine.h"
#include "motor_control.h"

static RobotState currentState = RobotState::STOP;

void stateMachineInit() {
    currentState = RobotState::STOP;
    motorStop();
}

void stateMachineUpdate(RobotState newState) {
    if (newState == currentState)
        return;

    switch (newState) {
    case RobotState::STOP:
        motorStop();
        break;
    case RobotState::FORWARD:
        motorForward();
        break;
    case RobotState::BACKWARD:
        motorBackward();
        break;
    case RobotState::LEFT:
        motorLeft();
        break;
    case RobotState::RIGHT:
        motorRight();
        break;
    default:
        motorStop();
        currentState = RobotState::STOP;
        return;
    }

    currentState = newState;
}
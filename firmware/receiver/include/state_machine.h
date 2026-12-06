#ifndef STATE_MACHINE_H
#define STATE_MACHINE_H
#include <stdint.h>

enum class RobotState : uint8_t {
    STOP = 0,
    FORWARD,
    BACKWARD,
    LEFT,
    RIGHT,
};

void stateMachineInit();
void stateMachineUpdate(RobotState newState);
#endif
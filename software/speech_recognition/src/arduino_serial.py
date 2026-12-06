PORT = "/dev/ttyACM0"
BAUD_RATE = 9600


def encode_command(command):
    if isinstance(command, str):
        command = command.upper().strip()

        if command == "FORWARD":
            encoded_command = "F\n"
        elif command == "BACKWARD":
            encoded_command = "B\n"
        elif command == "LEFT":
            encoded_command = "L\n"
        elif command == "RIGHT":
            encoded_command = "R\n"
        elif command == "STOP":
            encoded_command = "S\n"
        else:
            encoded_command = None
    else:
        return None

    return encoded_command


def send_command(serial_connection, encoded_command):
    if serial_connection is None or not serial_connection.is_open:
        return None

    if encoded_command is None:
        return None

    if not isinstance(encoded_command, str):
        return None

    command_bytes = encoded_command.encode("ascii")
    bytes_sent = serial_connection.write(command_bytes)
    return bytes_sent

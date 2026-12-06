def parse_command(text):
    text = text.lower().strip()

    if text in ("frente", "para frente", "vá para frente"):
        command = "FORWARD"
    elif text in ("trás", "para trás", "vá para trás"):
        command = "BACKWARD"
    elif text in ("esquerda", "vire à esquerda"):
        command = "LEFT"
    elif text in ("direita", "vire à direita"):
        command = "RIGHT"
    elif text == "pare":
        command = "STOP"
    else:
        command = None

    return command

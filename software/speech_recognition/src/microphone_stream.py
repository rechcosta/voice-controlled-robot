import queue
import threading
import time

import serial
import sounddevice as sd
from arduino_serial import (
    BAUD_RATE,
    PORT,
    encode_command,
    send_command,
)
from command_parser import parse_command
from vosk_recognizer import VoskRecognizer

SAMPLE_RATE = 16000
CHANNELS = 1
DTYPE = "int16"
BLOCK_SIZE = 4000


def wait_for_enter(stop_event):
    input("pressione ENTER para encerrar")
    stop_event.set()


def handle_text(text, serial_connection):
    if text is None:
        return

    print("reconhecido:", text)

    command = parse_command(text)
    print("comando:", command)

    if command is not None:
        encoded_command = encode_command(command)
        bytes_sent = send_command(serial_connection, encoded_command)
        print("bytes enviados: ", bytes_sent)


def main():
    dropped_blocks = 0
    recognizer = VoskRecognizer()
    audio_queue = queue.Queue(maxsize=10)
    stop_event = threading.Event()

    with serial.Serial(
        PORT, BAUD_RATE, timeout=1, write_timeout=1
    ) as serial_connection:
        time.sleep(2)

        def callback(indata, frames, time_info, status):
            nonlocal dropped_blocks

            audio_bytes = indata.tobytes()

            try:
                audio_queue.put_nowait(audio_bytes)
            except queue.Full:
                dropped_blocks += 1

        try:
            with sd.InputStream(
                samplerate=SAMPLE_RATE,
                channels=CHANNELS,
                dtype=DTYPE,
                blocksize=BLOCK_SIZE,
                callback=callback,
            ):
                thread = threading.Thread(target=wait_for_enter, args=(stop_event,))
                thread.start()

                while not stop_event.is_set():
                    try:
                        audio_bytes = audio_queue.get(timeout=0.1)
                        text = recognizer.process_audio(audio_bytes)
                        handle_text(text, serial_connection)

                    except queue.Empty:
                        continue

                thread.join()

            print("microfone encerrado")

            while True:
                try:
                    audio_bytes = audio_queue.get_nowait()
                except queue.Empty:
                    break

                text = recognizer.process_audio(audio_bytes)
                handle_text(text, serial_connection)

            final_text = recognizer.finish()
            handle_text(final_text, serial_connection)

            print("gravacao encerrada")
            print("blocos descartados:", dropped_blocks)

        finally:
            stop_command = encode_command("STOP")

            try:
                bytes_sent = send_command(serial_connection, stop_command)
                print(f"STOP enviado: {bytes_sent} bytes")

            except serial.SerialException as error:
                print(f"Falha ao enviar STOP: {error}")


if __name__ == "__main__":
    main()

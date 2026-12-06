import json

from vosk import KaldiRecognizer, Model


class VoskRecognizer:
    def __init__(self):
        self.model = Model("../models/vosk-model-small-pt-0.3")
        self.recognizer = KaldiRecognizer(self.model, 16000)

        print("modelo carregado com sucesso!")

    def process_audio(self, audio_bytes):
        if not self.recognizer.AcceptWaveform(audio_bytes):
            return None

        result = self.recognizer.Result()
        data = json.loads(result)
        text = data["text"]

        return text

    def finish(self):
        final_result = json.loads(self.recognizer.FinalResult())
        transcription = final_result["text"]

        return transcription

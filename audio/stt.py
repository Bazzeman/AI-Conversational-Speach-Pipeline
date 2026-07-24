import json
import sounddevice as sd
from vosk import Model, KaldiRecognizer

model = Model("model")  # vosk model folder
rec = KaldiRecognizer(model, 16000)

def listen():
    with sd.RawInputStream(samplerate=16000, blocksize=8000, dtype='int16', channels=1) as stream:
        print("Listening...")
        while True:
            data, _ = stream.read(4000)
            if rec.AcceptWaveform(data):
                result = json.loads(rec.Result())
                return result.get("text", "")
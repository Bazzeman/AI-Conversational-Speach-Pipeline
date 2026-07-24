from audio.stt import listen
from ai.responder import respond
from audio.tts import speak

while True:
    text = listen()
    if text:
        print("User:", text)
        response = respond(text)
        print("AI:", response)
        speak(response)
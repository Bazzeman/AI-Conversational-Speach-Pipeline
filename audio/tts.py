import subprocess
import yaml

config = yaml.safe_load(open("config.yaml"))

def speak(text):
    subprocess.run([
        "espeak-ng",
        "-v", config["tts"]["voice"],
        "-s", str(config["tts"]["speed"]),
        "-p", str(config["tts"]["pitch"]),
        text
    ])
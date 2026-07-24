import yaml

config = yaml.safe_load(open("config.yaml"))

def respond(user_text):
    prompt = config["ai"]["system_prompt"]
    return f"{prompt} You said: {user_text}"
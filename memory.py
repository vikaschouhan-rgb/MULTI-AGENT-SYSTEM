import json
import os

FILE_PATH = "memory.json"


def load_memory():

    if not os.path.exists(FILE_PATH):
        return []

    with open(FILE_PATH, "r") as f:
        return json.load(f)


def save_memory(messages):

    with open(FILE_PATH, "w") as f:
        json.dump(messages, f, indent=2)


def add_to_memory(message):

    memory = load_memory()

    memory.append(message)

    save_memory(memory)


def get_memory():

    return load_memory()
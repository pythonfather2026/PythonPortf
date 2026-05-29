import json

FILE = "runs.json"

runs = []


def save_runs():

    with open(FILE, "w", encoding="utf-8") as file:
        json.dump(
            runs,
            file,
            ensure_ascii=False,
            indent=4
        )


def load_runs():

    try:
        with open(FILE, "r", encoding="utf-8") as file:

            runs.clear()
            runs.extend(json.load(file))

    except FileNotFoundError:
        pass
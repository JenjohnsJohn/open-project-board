import json
import os
from pathlib import Path
import shlex
import sys
import tempfile


def save(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", dir=path.parent, delete=False, encoding="utf-8") as file:
        json.dump(data, file, allow_nan=False, sort_keys=True)
    os.replace(file.name, path)


def run(folder, command):
    state = folder / STATE
    backup = folder / (STATE + ".backup")
    if command == "restore":
        data = json.loads(backup.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            raise ValueError("invalid backup")
        save(state, data)
        return data
    data = json.loads(state.read_text(encoding="utf-8")) if state.exists() else {}
    if command == "backup":
        save(backup, data)
        return "backup saved"
    if command == "show":
        return data
    args = shlex.split(command)
    if not args:
        raise ValueError("missing command")
    output = handle(data, *args)
    save(state, data)
    return output
STATE = "open-project-board.json"

def handle(data, action, key, *args):
    if action == "column":
        return sorted(card for card, value in data.items() if value["state"] == key)
    if action == "add" and len(args) == 1 and key not in data:
        data[key] = {"title": args[0], "state": "todo"}
    elif action == "start" and key in data and data[key]["state"] == "todo":
        if sum(value["state"] == "active" for value in data.values()) >= 2:
            raise ValueError("work limit")
        data[key]["state"] = "active"
    elif action == "finish" and key in data and data[key]["state"] == "active":
        data[key]["state"] = "done"
    else:
        raise ValueError("invalid card transition")
    return data[key]


if __name__ == "__main__":
    print("open-project-board")
    print("show | backup | restore | quit")
    for line in sys.stdin:
        if line.strip() == "quit":
            break
        try:
            print(json.dumps(run(Path.cwd(), line.strip()), ensure_ascii=True))
        except (ValueError, KeyError, TypeError, OSError, IndexError) as error:
            print("Check input or local data:", type(error).__name__)

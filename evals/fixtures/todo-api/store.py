import json
import os

DATA_FILE = os.environ.get("TODO_DATA", "data.json")


def load():
    if not os.path.exists(DATA_FILE):
        return {"todos": [], "done_count": {}}
    with open(DATA_FILE, encoding="utf-8") as f:
        return json.load(f)


def save(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False)


def add_todo(user, title):
    data = load()
    todo_id = len(data["todos"]) + 1
    data["todos"].append({"id": todo_id, "user": user, "title": title, "done": False})
    save(data)
    return todo_id


def complete_todo(todo_id):
    data = load()
    for todo in data["todos"]:
        if todo["id"] == todo_id:
            if todo["done"]:
                return False
            todo["done"] = True
            user = todo["user"]
            data["done_count"][user] = data["done_count"].get(user, 0) + 1
            save(data)
            return True
    return False


def delete_todo(todo_id):
    data = load()
    data["todos"] = [t for t in data["todos"] if t["id"] != todo_id]
    save(data)

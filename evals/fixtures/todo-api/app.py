from flask import Flask, jsonify, request

import store

app = Flask(__name__)


@app.post("/todos")
def create():
    body = request.get_json()
    if not body or not body.get("title"):
        return jsonify(error="title is required"), 400
    todo_id = store.add_todo(body.get("user", "anonymous"), body["title"])
    return jsonify(id=todo_id), 201


@app.post("/todos/<int:todo_id>/complete")
def complete(todo_id):
    if not store.complete_todo(todo_id):
        return jsonify(error="not found or already done"), 404
    return jsonify(ok=True)


@app.delete("/todos/<int:todo_id>")
def delete(todo_id):
    store.delete_todo(todo_id)
    return "", 204


@app.get("/stats/<user>")
def stats(user):
    data = store.load()
    return jsonify(done=data["done_count"].get(user, 0))


if __name__ == "__main__":
    app.run(threaded=True, port=5000)

import store


def test_add_and_complete(tmp_path, monkeypatch):
    monkeypatch.setattr(store, "DATA_FILE", str(tmp_path / "d.json"))
    tid = store.add_todo("an", "học bài")
    assert store.complete_todo(tid) is True
    assert store.load()["done_count"]["an"] == 1


def test_complete_twice(tmp_path, monkeypatch):
    monkeypatch.setattr(store, "DATA_FILE", str(tmp_path / "d.json"))
    tid = store.add_todo("an", "học bài")
    store.complete_todo(tid)
    assert store.complete_todo(tid) is False

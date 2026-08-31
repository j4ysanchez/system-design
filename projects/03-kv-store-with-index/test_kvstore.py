import os

from kvstore import KVStore


def make_store(tmp_path):
    return KVStore(os.path.join(tmp_path, "data.csv"))


def test_put_and_get(tmp_path):
    store = make_store(tmp_path)
    store.put("a", "1")
    store.put("b", "2")
    assert store.get("a") == "1"
    assert store.get("b") == "2"


def test_get_missing_key_returns_none(tmp_path):
    store = make_store(tmp_path)
    assert store.get("nope") is None


def test_latest_write_wins(tmp_path):
    store = make_store(tmp_path)
    store.put("a", "1")
    store.put("a", "2")
    store.put("a", "3")
    assert store.get("a") == "3"


def test_indexed_get_matches_unindexed(tmp_path):
    store = make_store(tmp_path)
    for i in range(200):
        store.put(f"key-{i}", f"value-{i}")
    store.put("key-50", "updated")
    store.build_index()
    for i in range(200):
        expected = "updated" if i == 50 else f"value-{i}"
        assert store.get_indexed(f"key-{i}") == expected


def test_indexed_get_missing_key_returns_none(tmp_path):
    store = make_store(tmp_path)
    store.put("a", "1")
    store.build_index()
    assert store.get_indexed("nope") is None

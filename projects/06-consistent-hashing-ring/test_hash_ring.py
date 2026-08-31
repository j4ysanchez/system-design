from hash_ring import HashRing


def test_empty_ring_returns_none():
    ring = HashRing()
    assert ring.get_node("anything") is None


def test_single_node_owns_everything():
    ring = HashRing(nodes=["A"])
    for i in range(50):
        assert ring.get_node(f"key-{i}") == "A"


def test_lookup_is_deterministic():
    ring = HashRing(nodes=["A", "B", "C"])
    assert ring.get_node("some-key") == ring.get_node("some-key")


def test_removing_a_node_reroutes_only_its_keys():
    ring = HashRing(nodes=["A", "B", "C"], virtual_nodes=100)
    keys = [f"key-{i}" for i in range(2000)]
    before = {k: ring.get_node(k) for k in keys}

    ring.remove_node("B")
    after = {k: ring.get_node(k) for k in keys}

    # Every key that was NOT on B should be completely unaffected.
    for k in keys:
        if before[k] != "B":
            assert after[k] == before[k]
    # No key should now map to the removed node.
    assert all(v != "B" for v in after.values())


def test_adding_a_node_moves_roughly_one_over_n_keys():
    ring = HashRing(nodes=["A", "B", "C", "D"], virtual_nodes=200)
    keys = [f"key-{i}" for i in range(10_000)]
    before = {k: ring.get_node(k) for k in keys}

    ring.add_node("E")
    after = {k: ring.get_node(k) for k in keys}

    moved = sum(1 for k in keys if before[k] != after[k])
    fraction_moved = moved / len(keys)

    # With naive hash(key) % N, adding a 5th node would remap ~100% of keys.
    # Consistent hashing should move roughly 1/5 (~20%), and definitely
    # nowhere close to a full reshuffle.
    assert fraction_moved < 0.40


def test_virtual_nodes_distribute_load_reasonably_evenly():
    ring = HashRing(nodes=["A", "B", "C", "D"], virtual_nodes=200)
    keys = [f"key-{i}" for i in range(10_000)]
    counts: dict[str, int] = {}
    for k in keys:
        node = ring.get_node(k)
        counts[node] = counts.get(node, 0) + 1

    # Expect roughly 2500 keys per node; allow generous slack for hash variance.
    for node in ["A", "B", "C", "D"]:
        assert 1500 < counts.get(node, 0) < 3500

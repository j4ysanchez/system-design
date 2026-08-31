from loadbalancer import LeastConnectionsBalancer, RoundRobinBalancer, Worker


def make_workers(n):
    return [Worker(f"w{i}") for i in range(n)]


def test_worker_handle_tracks_stats():
    w = Worker("w0")
    w.handle(2.0)
    assert w.total_jobs_handled == 1
    assert w.total_busy_time == 2.0
    assert w.active_connections == 0  # back to 0 after handling completes


def test_round_robin_cycles_in_order():
    workers = make_workers(3)
    lb = RoundRobinBalancer(workers)
    chosen = [lb.route().name for _ in range(6)]
    assert chosen == ["w0", "w1", "w2", "w0", "w1", "w2"]


def test_round_robin_distributes_evenly_by_count():
    workers = make_workers(3)
    lb = RoundRobinBalancer(workers)
    for _ in range(9):
        lb.route().handle(1.0)
    assert all(w.total_jobs_handled == 3 for w in workers)


def test_least_connections_picks_idlest_worker():
    workers = make_workers(3)
    workers[0].active_connections = 5
    workers[1].active_connections = 1
    workers[2].active_connections = 3
    lb = LeastConnectionsBalancer(workers)
    assert lb.route().name == "w1"


def test_least_connections_adapts_as_load_changes():
    workers = make_workers(2)
    lb = LeastConnectionsBalancer(workers)
    # w0 gets a long-running job (simulated by manually bumping its counter,
    # since handle() completes synchronously in this simulation).
    workers[0].active_connections = 1
    chosen = lb.route()
    assert chosen.name == "w1"

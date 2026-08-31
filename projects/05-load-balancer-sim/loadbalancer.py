"""Load balancer simulation: round robin vs least-connections.

See README.md for the spec. No real network involved — `handle()` just
simulates work by tracking counters, so this runs instantly and deterministically
under test.
"""
from __future__ import annotations


class Worker:
    def __init__(self, name: str):
        self.name = name
        self.active_connections = 0
        self.total_jobs_handled = 0
        self.total_busy_time = 0.0
        self.is_healthy = True

    def handle(self, job_duration: float) -> None:
        """TODO: simulate handling one job of length job_duration (seconds,
        just a number — no real sleeping). Increment active_connections
        before, decrement after, and update total_jobs_handled /
        total_busy_time.
        """
        raise NotImplementedError


class RoundRobinBalancer:
    def __init__(self, workers: list[Worker]):
        self.workers = workers
        # TODO: track whatever state you need to cycle through workers in order.

    def route(self) -> Worker:
        """TODO: return the next worker in round-robin order."""
        raise NotImplementedError


class LeastConnectionsBalancer:
    def __init__(self, workers: list[Worker]):
        self.workers = workers

    def route(self) -> Worker:
        """TODO: return the worker with the fewest active_connections."""
        raise NotImplementedError

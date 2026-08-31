# Project 5: Load Balancer Simulator

Pairs with: [Curriculum Day 7 — Load Balancing](../../curriculum/week-2-scaling-and-distribution/07-load-balancing.md)

## Task

In `loadbalancer.py`, implement a simulation (no real network needed) of two routing algorithms over a set of mock backend workers with randomized processing times:

- `class Worker` — has `.active_connections` (int) and a `.handle(job_duration)` method that simulates processing (increment `active_connections`, "process" for `job_duration`, decrement `active_connections`, record total jobs handled and total time busy).
- `class RoundRobinBalancer(workers)` — `.route() -> Worker` cycles through workers in order.
- `class LeastConnectionsBalancer(workers)` — `.route() -> Worker` picks the worker with the fewest `active_connections` (ties broken arbitrarily).

Then write a small simulation script (`simulate.py`, not graded, just for you) that:
1. Creates a mix of jobs with varied durations (some cheap, some expensive — mirroring the curriculum's `GET /health` vs `POST /generate-report` example).
2. Runs the same job list through both balancers.
3. Reports total time each backend spent busy under each strategy.

You should observe round robin creates uneven load when job costs vary, while least-connections evens it out.

## Self-check

```
pytest test_loadbalancer.py
```

## Stretch goal (Day 15 tie-in)

Add a `Worker.is_healthy` flag and a health-check step to the balancer's `.route()` that skips unhealthy workers — then simulate one worker "dying" mid-run and verify the balancer routes around it.

"""Back-of-the-envelope capacity calculator.

See README.md and curriculum/week-1-foundations/03-capacity-estimation.md.
"""

SECONDS_PER_DAY = 86_400


def estimate(
    dau: int,
    requests_per_user_per_day: float,
    avg_payload_bytes: int,
    retention_days: int,
) -> dict:
    """TODO: return a dict with keys:
      - "qps": average requests/sec (float)
      - "daily_bandwidth_bytes": total bytes/day (int)
      - "total_storage_bytes": bytes retained over retention_days (int)
    """
    raise NotImplementedError

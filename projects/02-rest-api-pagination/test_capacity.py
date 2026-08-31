from capacity import estimate


def test_qps_roughly_dau_times_requests_over_a_day():
    result = estimate(
        dau=100_000,
        requests_per_user_per_day=10,
        avg_payload_bytes=1_000,
        retention_days=1,
    )
    # 100,000 * 10 requests / 86,400s
    assert abs(result["qps"] - (1_000_000 / 86_400)) < 0.01


def test_daily_bandwidth_scales_with_payload_size():
    small = estimate(10_000, 5, 1_000, 1)
    large = estimate(10_000, 5, 2_000, 1)
    assert large["daily_bandwidth_bytes"] == 2 * small["daily_bandwidth_bytes"]


def test_storage_scales_with_retention():
    one_day = estimate(10_000, 5, 1_000, retention_days=1)
    thirty_days = estimate(10_000, 5, 1_000, retention_days=30)
    assert thirty_days["total_storage_bytes"] == 30 * one_day["total_storage_bytes"]

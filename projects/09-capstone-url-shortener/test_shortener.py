import pytest

from shortener import RateLimitExceeded, UrlShortener, _encode_base62


# Minimal local fakes so this test suite doesn't depend on Project 4 / 7
# being finished yet — swap these for your real LRUCache / TokenBucketLimiter
# once you've built them, per the README.
class FakeCache:
    def __init__(self):
        self.store = {}
        self.hits = 0
        self.misses = 0

    def get(self, key):
        if key in self.store:
            self.hits += 1
            return self.store[key]
        self.misses += 1
        return None

    def put(self, key, value):
        self.store[key] = value


class AlwaysAllow:
    def allow(self, client_id):
        return True


class AlwaysDeny:
    def allow(self, client_id):
        return False


def test_base62_encoding_roundtrip_is_deterministic():
    assert _encode_base62(0) == "0"
    assert _encode_base62(61) != _encode_base62(62)
    assert len({_encode_base62(i) for i in range(1000)}) == 1000  # no collisions


def test_shorten_then_resolve():
    shortener = UrlShortener()
    code = shortener.shorten("https://example.com/very/long/path")
    assert shortener.resolve(code) == "https://example.com/very/long/path"


def test_resolve_unknown_code_returns_none():
    shortener = UrlShortener()
    assert shortener.resolve("doesnotexist") is None


def test_different_urls_get_different_codes():
    shortener = UrlShortener()
    c1 = shortener.shorten("https://a.com")
    c2 = shortener.shorten("https://b.com")
    assert c1 != c2


def test_rate_limiter_blocks_when_denied():
    shortener = UrlShortener(rate_limiter=AlwaysDeny())
    with pytest.raises(RateLimitExceeded):
        shortener.shorten("https://example.com", client_id="user-1")


def test_rate_limiter_allows_when_permitted():
    shortener = UrlShortener(rate_limiter=AlwaysAllow())
    code = shortener.shorten("https://example.com", client_id="user-1")
    assert shortener.resolve(code) == "https://example.com"


def test_resolve_populates_cache_on_miss_then_hits_it():
    cache = FakeCache()
    shortener = UrlShortener(cache=cache)
    code = shortener.shorten("https://example.com")

    assert shortener.resolve(code) == "https://example.com"
    assert cache.misses == 1
    assert cache.hits == 0

    assert shortener.resolve(code) == "https://example.com"
    assert cache.hits == 1  # second call served from cache

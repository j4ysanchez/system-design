"""In-memory articles resource with cursor-based pagination.

See README.md for the spec.
"""
from itertools import count
from time import time

_articles: dict[int, dict] = {}
_id_counter = count(1)


def create_article(title: str, body: str) -> dict:
    """TODO: create an article with an auto-incrementing id and created_at,
    store it in _articles, and return it.
    """
    raise NotImplementedError


def list_articles(cursor: int | None = None, limit: int = 10) -> dict:
    """TODO: return {"items": [...], "next_cursor": int | None}.

    Items are those with id > cursor (or all, if cursor is None), ordered by
    id ascending, capped at `limit`. next_cursor is the id of the last item
    returned, or None if this page reached the end of the data.
    """
    raise NotImplementedError

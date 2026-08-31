import api


def setup_function():
    api._articles.clear()
    api._id_counter = api.count(1)


def test_create_article_has_id_and_created_at():
    a = api.create_article("Hello", "World")
    assert a["id"] == 1
    assert a["title"] == "Hello"
    assert a["body"] == "World"
    assert "created_at" in a


def test_ids_auto_increment():
    a1 = api.create_article("A", "1")
    a2 = api.create_article("B", "2")
    assert a2["id"] == a1["id"] + 1


def test_list_first_page():
    for i in range(15):
        api.create_article(f"title-{i}", "body")
    page = api.list_articles(cursor=None, limit=10)
    assert len(page["items"]) == 10
    assert [a["id"] for a in page["items"]] == list(range(1, 11))
    assert page["next_cursor"] == 10


def test_list_second_page_uses_cursor():
    for i in range(15):
        api.create_article(f"title-{i}", "body")
    page1 = api.list_articles(cursor=None, limit=10)
    page2 = api.list_articles(cursor=page1["next_cursor"], limit=10)
    assert [a["id"] for a in page2["items"]] == list(range(11, 16))
    assert page2["next_cursor"] is None


def test_pagination_unaffected_by_insertion_between_pages():
    for i in range(10):
        api.create_article(f"title-{i}", "body")
    page1 = api.list_articles(cursor=None, limit=5)
    # Insert a new article "between" pages — cursor-based pagination should
    # still return the correct next 5 items, unlike offset pagination.
    api.create_article("new", "body")
    page2 = api.list_articles(cursor=page1["next_cursor"], limit=5)
    assert [a["id"] for a in page2["items"]] == [6, 7, 8, 9, 10]

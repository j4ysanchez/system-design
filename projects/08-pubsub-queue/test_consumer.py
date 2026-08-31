from consumer import IdempotentConsumer


def test_handler_called_once_for_a_new_message():
    calls = []
    consumer = IdempotentConsumer(handler=lambda m: calls.append(m))
    consumer.handle({"id": "msg-1", "amount": 10})
    assert calls == [{"id": "msg-1", "amount": 10}]


def test_duplicate_message_is_not_reapplied():
    """Simulates at-least-once redelivery: the same message id arrives twice."""
    total_charged = {"amount": 0}

    def charge(message):
        total_charged["amount"] += message["amount"]

    consumer = IdempotentConsumer(handler=charge)
    message = {"id": "order-42", "amount": 10}

    consumer.handle(message)
    consumer.handle(message)  # duplicate delivery
    consumer.handle(message)  # duplicate delivery again

    assert total_charged["amount"] == 10  # charged exactly once, not 30


def test_duplicates_skipped_counter_increments():
    consumer = IdempotentConsumer(handler=lambda m: None)
    message = {"id": "msg-1"}
    consumer.handle(message)
    consumer.handle(message)
    consumer.handle(message)
    assert consumer.duplicates_skipped == 2


def test_different_message_ids_are_both_applied():
    calls = []
    consumer = IdempotentConsumer(handler=lambda m: calls.append(m["id"]))
    consumer.handle({"id": "a"})
    consumer.handle({"id": "b"})
    assert calls == ["a", "b"]

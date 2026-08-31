from broker import InMemoryBroker


def test_single_subscriber_receives_message():
    broker = InMemoryBroker()
    received = []
    broker.subscribe("orders", lambda msg: received.append(msg))
    broker.publish("orders", {"id": "1", "amount": 10})
    assert received == [{"id": "1", "amount": 10}]


def test_publish_with_no_subscribers_does_nothing():
    broker = InMemoryBroker()
    broker.publish("orders", {"id": "1"})  # should not raise


def test_fan_out_to_multiple_subscribers():
    broker = InMemoryBroker()
    charged, inventory_updated, emailed = [], [], []
    broker.subscribe("order_placed", lambda m: charged.append(m["id"]))
    broker.subscribe("order_placed", lambda m: inventory_updated.append(m["id"]))
    broker.subscribe("order_placed", lambda m: emailed.append(m["id"]))

    broker.publish("order_placed", {"id": "order-1"})

    assert charged == ["order-1"]
    assert inventory_updated == ["order-1"]
    assert emailed == ["order-1"]


def test_subscribers_on_different_topics_are_independent():
    broker = InMemoryBroker()
    orders_received, users_received = [], []
    broker.subscribe("orders", lambda m: orders_received.append(m))
    broker.subscribe("users", lambda m: users_received.append(m))

    broker.publish("orders", {"id": "o1"})

    assert orders_received == [{"id": "o1"}]
    assert users_received == []

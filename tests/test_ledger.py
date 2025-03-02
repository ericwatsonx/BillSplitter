from billsplitter.ledger import Ledger


def test_simple_split():
    led = Ledger()
    led.add_person("Alice")
    led.add_person("Bob")
    led.add_item("Pizza", 20.0, paid_by="Alice", shares=[1, 1])
    bal = led.summary()
    assert bal["Alice"] == 10.0
    assert bal["Bob"] == -10.0


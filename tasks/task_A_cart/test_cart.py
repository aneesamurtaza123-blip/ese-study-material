from cart import checkout


def test_single_customer():
    assert checkout([("pen", 1.50, 2), ("notebook", 3.00, 1)]) == 6.00


def test_two_customers_in_a_row():
    first = checkout([("pen", 1.50, 2)])
    second = checkout([("mug", 8.00, 1)])
    assert first == 3.00
    assert second == 8.00


if __name__ == "__main__":
    for t in (test_single_customer, test_two_customers_in_a_row):
        try:
            t(); print("PASS", t.__name__)
        except AssertionError:
            print("FAIL", t.__name__)

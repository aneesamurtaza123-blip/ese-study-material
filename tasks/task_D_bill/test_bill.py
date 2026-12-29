from bill import split_bill


def cents(x):
    return round(x * 100)


def test_even_split():
    shares = split_bill(30.00, {"Ana": 10, "Ben": 10, "Cem": 10})
    assert shares == {"Ana": 10.00, "Ben": 10.00, "Cem": 10.00}


def test_shares_add_up():
    shares = split_bill(10.00, {"Ana": 1, "Ben": 1, "Cem": 1})
    assert sum(cents(v) for v in shares.values()) == 1000


if __name__ == "__main__":
    for t in (test_even_split, test_shares_add_up):
        try:
            t(); print("PASS", t.__name__)
        except AssertionError:
            print("FAIL", t.__name__)

from bookings import busy_blocks


def test_simple():
    assert busy_blocks([(540, 600), (590, 660)]) == [(540, 660)]


def test_long_meeting_around_short_one():
    # 9:00-12:00 and 10:00-10:30 and 12:00-13:00
    assert busy_blocks([(540, 720), (600, 630), (720, 780)]) == [(540, 780)]


if __name__ == "__main__":
    for t in (test_simple, test_long_meeting_around_short_one):
        try:
            t(); print("PASS", t.__name__)
        except AssertionError:
            print("FAIL", t.__name__)

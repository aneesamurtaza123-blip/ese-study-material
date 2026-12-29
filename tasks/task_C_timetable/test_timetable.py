from timetable import next_session, sort_sessions

DAY = [
    {"title": "Algorithms", "start": "14:00"},
    {"title": "Databases", "start": "11:15"},
    {"title": "Python basics", "start": "8:30"},
]


def test_afternoon():
    assert next_session(DAY, "13:00") == "Algorithms"


def test_morning():
    assert next_session(DAY, "9:00") == "Databases"


def test_order():
    titles = [s["title"] for s in sort_sessions(DAY)]
    assert titles == ["Python basics", "Databases", "Algorithms"]


if __name__ == "__main__":
    for t in (test_afternoon, test_morning, test_order):
        try:
            t(); print("PASS", t.__name__)
        except AssertionError:
            print("FAIL", t.__name__)

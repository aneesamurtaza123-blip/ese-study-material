from grades import summary


def test_total():
    assert summary(["Ana;40", "Ben;35"])["total"] == 75


def test_count_and_best():
    result = summary(["Ana;40", "Ben;35", "Cem;", "Dua;52"])
    assert result["count"] == 3
    assert result["best"] == 52


if __name__ == "__main__":
    for t in (test_total, test_count_and_best):
        try:
            t(); print("PASS", t.__name__)
        except AssertionError:
            print("FAIL", t.__name__)

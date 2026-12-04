from judge import split_line, hour_of, top, busiest


def test_split_line_rejects_any_empty_field():
    line = "07:14:22|192.168.1.1||200|0.5"
    assert split_line(line) is None


def test_hour_of_accepts_single_digit_hour():
    assert hour_of("7:14:22") == 7


def test_top_includes_most_frequent_item():
    counts = {"192.168.1.1": 10, "192.168.1.2": 8, "192.168.1.3": 5}
    assert top(counts, 2) == [("192.168.1.1", 10), ("192.168.1.2", 8)]


def test_busiest_returns_smaller_hour_on_tie():
    hours = {7: 10, 8: 10, 9: 5}
    assert busiest(hours) == 7


if __name__ == "__main__":
    test_busiest_returns_smaller_hour_on_tie()
    test_hour_of_accepts_single_digit_hour()
    test_split_line_rejects_any_empty_field()
    test_top_includes_most_frequent_item()

    print("All passed")

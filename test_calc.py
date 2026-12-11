from calc import average, pairs


def test_average_of_three():
    assert average([1, 2, 3]) == 2


def test_average_of_empty_list():
    assert average([]) == 0


def test_pairs():
    assert pairs([1, 2, 3, 4]) == [(1, 2), (3, 4)]

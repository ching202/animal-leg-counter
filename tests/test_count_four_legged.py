from src.count_four_legged import count_four_legged_animals

# Normal cases (3+)
def test_example_1():
    assert count_four_legged_animals(["lion", "monkey", "deer", "snake", "elephant"]) == 3

def test_example_2():
    assert count_four_legged_animals(["frog", "horse", "spider", "ant"]) == 1

def test_multiple_four_legged():
    assert count_four_legged_animals(["dog", "cat", "horse"]) == 3

# Edge cases (3+)
def test_empty_list():
    assert count_four_legged_animals([]) == 0

def test_unknown_animals_ignored():
    assert count_four_legged_animals(["dragon", "unicorn", "lion"]) == 1

def test_case_insensitive():
    assert count_four_legged_animals(["LiOn", "DeEr", "MONKEY"]) == 2

def test_none_input():
    assert count_four_legged_animals(None) == 0

def test_non_string_entries_ignored():
    assert count_four_legged_animals(["lion", 123, None, "deer"]) == 2

def test_non_iterable_returns_zero():
    assert count_four_legged_animals(42) == 0

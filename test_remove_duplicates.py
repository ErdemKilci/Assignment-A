import pytest
from remove_duplicates import remove_duplicates


def test_empty_list():
    assert remove_duplicates([]) == []


def test_no_duplicates():
    assert remove_duplicates([1, 2, 3]) == [1, 2, 3]


def test_all_duplicates():
    assert remove_duplicates([1, 1, 2, 2]) == []


def test_mixed():
    assert remove_duplicates([1, 2, 3, 2, 4, 1]) == [3, 4]


def test_preserves_order():
    assert remove_duplicates([5, 3, 5, 1, 3, 7]) == [1, 7]


def test_single_element():
    assert remove_duplicates([42]) == [42]


def test_strings():
    assert remove_duplicates(["a", "b", "a", "c"]) == ["b", "c"]


def test_triple_duplicates():
    assert remove_duplicates([1, 1, 1, 2]) == [2]

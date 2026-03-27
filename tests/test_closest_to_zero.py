import pytest
from closest_to_zero import closest_to_zero


def test_empty_list_returns_zero():
    assert closest_to_zero([]) == 0


def test_single_element():
    assert closest_to_zero([5]) == 5


def test_single_negative_element():
    assert closest_to_zero([-3]) == -3


def test_multiple_elements():
    assert closest_to_zero([7, -3, 2, -8]) == 2


def test_positive_preferred_when_tied():
    assert closest_to_zero([-5, 5]) == 5
    assert closest_to_zero([3, -3, -2, 2]) == 2


def test_all_negative():
    assert closest_to_zero([-10, -5, -1]) == -1


def test_all_positive():
    assert closest_to_zero([10, 5, 1]) == 1


def test_contains_zero():
    assert closest_to_zero([3, -1, 0, 5]) == 0

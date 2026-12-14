import pytest

from algopack.datasets import (
    duplicate_numbers,
    nearly_sorted_numbers,
    random_numbers,
    reverse_numbers,
    sorted_numbers,
)
from algopack.gcd import gcd_iter, gcd_rec
from algopack.sorting import insertion_sort, merge_sort
from algopack.stack import Stack


def test_insertion_sort():
    assert insertion_sort([]) == []
    assert insertion_sort([7]) == [7]
    assert insertion_sort([1, 2, 3]) == [1, 2, 3]
    assert insertion_sort([3, 2, 1]) == [1, 2, 3]
    assert insertion_sort([2, 1, 2]) == [1, 2, 2]
    assert insertion_sort([-3, 0, -5]) == [-5, -3, 0]


def test_merge_sort():
    assert merge_sort([]) == []
    assert merge_sort([7]) == [7]
    assert merge_sort([1, 2, 3]) == [1, 2, 3]
    assert merge_sort([3, 2, 1]) == [1, 2, 3]
    assert merge_sort([2, 1, 2]) == [1, 2, 2]
    assert merge_sort([-3, 0, -5]) == [-5, -3, 0]


def test_sort_keeps_input():
    numbers = [3, 1, 2]

    result = insertion_sort(numbers)
    assert result is not numbers
    assert numbers == [3, 1, 2]

    result = merge_sort(numbers)
    assert result is not numbers
    assert numbers == [3, 1, 2]


def test_sort_wrong_type():
    with pytest.raises(TypeError):
        insertion_sort((1, 2))
    with pytest.raises(TypeError):
        insertion_sort([1, "2"])
    with pytest.raises(TypeError):
        merge_sort((1, 2))
    with pytest.raises(TypeError):
        merge_sort([1, "2"])


def test_gcd_iter():
    assert gcd_iter(48, 18) == 6
    assert gcd_iter(-18, -48) == 6
    assert gcd_iter(0, -7) == 7
    assert gcd_iter(0, 0) == 0
    with pytest.raises(TypeError):
        gcd_iter(4, "2")


def test_gcd_rec():
    assert gcd_rec(48, 18) == 6
    assert gcd_rec(-18, -48) == 6
    assert gcd_rec(0, -7) == 7
    assert gcd_rec(0, 0) == 0
    with pytest.raises(TypeError):
        gcd_rec(4, "2")


def test_stack():
    stack = Stack()
    assert not stack
    assert len(stack) == 0

    stack.push(1)
    stack.push(2)
    assert stack
    assert stack.last_el() == 2
    assert len(stack) == 2
    assert stack.pop() == 2
    assert stack.pop() == 1
    assert not stack

    with pytest.raises(IndexError):
        stack.pop()
    with pytest.raises(IndexError):
        stack.last_el()


def test_dataset_seed():
    assert random_numbers(30, seed=42) == random_numbers(30, seed=42)
    assert sorted_numbers(30, seed=42) == sorted_numbers(30, seed=42)
    assert reverse_numbers(30, seed=42) == reverse_numbers(30, seed=42)
    assert nearly_sorted_numbers(30, seed=42) == nearly_sorted_numbers(30, seed=42)
    assert duplicate_numbers(30, seed=42) == duplicate_numbers(30, seed=42)


def test_dataset_size():
    assert len(random_numbers(30, seed=42)) == 30
    assert len(sorted_numbers(30, seed=42)) == 30
    assert len(reverse_numbers(30, seed=42)) == 30
    assert len(nearly_sorted_numbers(30, seed=42)) == 30
    assert len(duplicate_numbers(30, seed=42)) == 30

    assert random_numbers(0, seed=42) == []
    assert sorted_numbers(0, seed=42) == []
    assert reverse_numbers(0, seed=42) == []
    assert nearly_sorted_numbers(0, seed=42) == []
    assert duplicate_numbers(0, seed=42) == []


def test_insertion_sort_stability():
    people = [("Вера", 2), ("Борис", 1), ("Аня", 2)]
    result = insertion_sort(people, key=lambda person: person[1])
    assert result == [("Борис", 1), ("Вера", 2), ("Аня", 2)]
    assert people == [("Вера", 2), ("Борис", 1), ("Аня", 2)]


def test_merge_sort_stability():
    people = [("Вера", 2), ("Борис", 1), ("Аня", 2)]
    result = merge_sort(people, key=lambda person: person[1])
    assert result == [("Борис", 1), ("Вера", 2), ("Аня", 2)]
    assert people == [("Вера", 2), ("Борис", 1), ("Аня", 2)]


def test_sort_by_index():
    people = [("Вера", 2), ("Борис", 1), ("Аня", 2)]
    expected = [("Борис", 1), ("Вера", 2), ("Аня", 2)]
    assert insertion_sort(people, key=1) == expected
    assert merge_sort(people, key=1) == expected
    assert merge_sort(people, key=0) == [("Аня", 2), ("Борис", 1), ("Вера", 2)]

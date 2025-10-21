import pytest
from src.number_asc_order import NumberAscOrder
from src.custom_stack_class import CustomStack, StackEmptyException


def test_sort_returns_sorted_list_of_numbers():
    stack = CustomStack(6)
    numbers = [42, 3, 25, 10, 7, 19]
    for n in numbers:
        stack.push(n)

    sorter = NumberAscOrder()
    result = sorter.sort(stack)

    assert result == sorted(numbers)
    assert stack.size() == 6
    assert stack.top() == 19


def test_sort_empty_stack_raises_exception():
    stack = CustomStack(6)
    sorter = NumberAscOrder()

    with pytest.raises(StackEmptyException):
        sorter.sort(stack)


def test_sort_with_invalid_parameter_type():
    sorter = NumberAscOrder()

    with pytest.raises(TypeError):
        sorter.sort([1, 2, 3])

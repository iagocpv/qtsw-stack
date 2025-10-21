import pytest
from src.custom_stack_class import CustomStack, StackEmptyException, StackFullException


def test_push_one_element_in_stack():
    stack = CustomStack(5)
    stack.push(5.0)

    assert not stack.is_empty()
    assert stack.top() == 5.0
    assert stack.size() == 1


def test_push_until_full_then_raise_exception():
    stack = CustomStack(2)
    stack.push(1)
    stack.push(2)
    with pytest.raises(StackFullException):
        stack.push(3)


def test_pop_returns_last_element():
    stack = CustomStack(3)
    stack.push("A")
    stack.push("B")

    top = stack.pop()
    assert top == "B"
    assert stack.size() == 1


def test_pop_from_empty_stack_raises_exception():
    stack = CustomStack(3)
    with pytest.raises(StackEmptyException):
        stack.pop()


def test_top_returns_last_element_without_removing():
    stack = CustomStack(3)
    stack.push("X")
    stack.push("Y")

    top_before = stack.top()
    assert top_before == "Y"
    assert stack.size() == 2  # Ainda tem os dois elementos


def test_top_on_empty_stack_raises_exception():
    stack = CustomStack(1)
    with pytest.raises(StackEmptyException):
        stack.top()


def test_is_empty_and_size_work_correctly():
    stack = CustomStack(10)
    assert stack.is_empty()
    stack.push(123)
    assert not stack.is_empty()
    assert stack.size() == 1

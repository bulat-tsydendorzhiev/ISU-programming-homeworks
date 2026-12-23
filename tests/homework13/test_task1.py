import pytest
from homework13.task1 import fibonacci_generator


@pytest.mark.parametrize(
    "n, expected",
    [
        (0, []),
        (1, [0]),
        (2, [0, 1]),
        (5, [0, 1, 1, 2, 3]),
        (10, [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]),
    ],
)
def test_fibonacci_valid(n, expected):
    assert list(fibonacci_generator(n)) == expected


def test_fibonacci_is_generator():
    gen = fibonacci_generator(3)
    assert next(gen) == 0
    assert next(gen) == 1
    assert next(gen) == 1
    with pytest.raises(StopIteration):
        next(gen)


def test_fibonacci_negative():
    with pytest.raises(ValueError):
        list(fibonacci_generator(-1))


@pytest.mark.parametrize("invalid_input", [3.5, "5", None, True])
def test_fibonacci_invalid_type(invalid_input):
    with pytest.raises(TypeError):
        list(fibonacci_generator(invalid_input))

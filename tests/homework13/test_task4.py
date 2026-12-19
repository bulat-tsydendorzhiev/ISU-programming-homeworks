import pytest
from homework13.task4 import primes_in_range_generator


@pytest.mark.parametrize(
    "start, end, expected",
    [
        (10, 30, [11, 13, 17, 19, 23, 29]),   # Стандартный случай
        (2, 11, [2, 3, 5, 7, 11]),            # Включение обеих границ (2 и 11)
        (-10, 5, [2, 3, 5]),                  # Отрицательная нижняя граница
        (0, 1, []),                           # Диапазон без простых чисел
        (24, 28, []),                         # Составные числа без простых внутри
        (7, 7, [7]),                          # Диапазон из одного простого числа
        (8, 8, []),                           # Диапазон из одного составного числа
    ],
)
def test_primes_in_range_valid(start, end, expected):
    assert list(primes_in_range_generator(start, end)) == expected


def test_primes_in_range_is_generator():
    gen = primes_in_range_generator(1, 5)
    assert next(gen) == 2
    assert next(gen) == 3
    assert next(gen) == 5
    with pytest.raises(StopIteration):
        next(gen)


def test_primes_in_range_invalid_order():
    with pytest.raises(ValueError):
        list(primes_in_range_generator(20, 10))


@pytest.mark.parametrize(
    "start, end",
    [
        (1.5, 10),
        (1, 10.5),
        ("1", 10),
        (1, None),
        (True, 10),
        (1, False),
    ],
)
def test_primes_in_range_invalid_types(start, end):
    with pytest.raises(TypeError):
        list(primes_in_range_generator(start, end))

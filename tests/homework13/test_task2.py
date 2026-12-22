import pytest
from homework13.task2 import prime_factors_generator


@pytest.mark.parametrize(
    "n, expected",
    [
        (1, []),                      # У 1 нет простых множителей
        (2, [2]),                     # Наименьшее простое число
        (13, [13]),                   # Простое число
        (12, [2, 2, 3]),              # Составное число с повторяющимися множителями
        (315, [3, 3, 5, 7]),          # Несколько разных нечетных множителей
        (1024, [2] * 10),             # Степень двойки
        (999999937, [999999937]),     # Большое простое число
    ],
)
def test_prime_factors_valid(n, expected):
    assert list(prime_factors_generator(n)) == expected


def test_prime_factors_is_generator():
    gen = prime_factors_generator(18)
    assert next(gen) == 2
    assert next(gen) == 3
    assert next(gen) == 3
    with pytest.raises(StopIteration):
        next(gen)


@pytest.mark.parametrize("invalid_value", [0, -10, -1])
def test_prime_factors_non_positive(invalid_value):
    with pytest.raises(ValueError):
        list(prime_factors_generator(invalid_value))


@pytest.mark.parametrize("invalid_type", [3.14, "12", None, False])
def test_prime_factors_invalid_type(invalid_type):
    with pytest.raises(TypeError):
        list(prime_factors_generator(invalid_type))

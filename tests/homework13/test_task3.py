import pytest
from homework13.task3 import powers_generator


@pytest.mark.parametrize(
    "base, max_exponent, expected",
    [
        (2, 0, [1]),                        # Нулевой показатель степени
        (2, 5, [1, 2, 4, 8, 16, 32]),       # Положительное целое основание
        (5, 3, [1, 5, 25, 125]),            # Другое целое основание
        (-3, 4, [1, -3, 9, -27, 81]),       # Отрицательное основание
        (0, 3, [1, 0, 0, 0]),               # Основание равно нулю
        (1, 4, [1, 1, 1, 1, 1]),            # Основание равно единице
    ],
)
def test_powers_integers(base, max_exponent, expected):
    assert list(powers_generator(base, max_exponent)) == expected


def test_powers_float():
    result = list(powers_generator(0.5, 3))
    assert result == pytest.approx([1.0, 0.5, 0.25, 0.125])


def test_powers_is_generator():
    gen = powers_generator(3, 2)
    assert next(gen) == 1
    assert next(gen) == 3
    assert next(gen) == 9
    with pytest.raises(StopIteration):
        next(gen)


def test_powers_negative_exponent():
    with pytest.raises(ValueError):
        list(powers_generator(2, -1))


@pytest.mark.parametrize("invalid_base", ["2", None, True, [2]])
def test_powers_invalid_base_type(invalid_base):
    with pytest.raises(TypeError):
        list(powers_generator(invalid_base, 3))


@pytest.mark.parametrize("invalid_exp", [2.5, "3", None, False])
def test_powers_invalid_exponent_type(invalid_exp):
    with pytest.raises(TypeError):
        list(powers_generator(2, invalid_exp))

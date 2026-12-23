from collections.abc import Iterator


def powers_generator(base: int | float, max_exponent: int) -> Iterator[int | float]:
    if isinstance(base, bool) or not isinstance(base, (int, float)):
        raise TypeError("Основание степени должно быть числом")
    
    if isinstance(max_exponent, bool) or not isinstance(max_exponent, int):
        raise TypeError("Показатель степени должен быть целым числом")
    
    if max_exponent < 0:
        raise ValueError("Максимальный показатель степени не может быть отрицательным")

    current = 1 if isinstance(base, int) else 1.0
    for _ in range(max_exponent + 1):
        yield current
        current *= base

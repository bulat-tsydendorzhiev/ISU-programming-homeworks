from collections.abc import Iterator


def fibonacci_generator(n: int) -> Iterator[int]:
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("Количество элементов должно быть целым числом")
    if n < 0:
        raise ValueError("Количество элементов не может быть отрицательным")

    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b

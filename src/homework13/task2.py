from collections.abc import Iterator


def prime_factors_generator(n: int) -> Iterator[int]:
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("Число должно быть целым")
    if n < 1:
        raise ValueError("Число должно быть больше или равно 1")

    while n % 2 == 0:
        yield 2
        n //= 2

    factor = 3
    while factor * factor <= n:
        while n % factor == 0:
            yield factor
            n //= factor
        factor += 2

    # Число является простым.
    if n > 1:
        yield n

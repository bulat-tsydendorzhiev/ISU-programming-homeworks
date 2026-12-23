from collections.abc import Iterator
import math


def _is_prime(num: int) -> bool:
    if num < 2:
        return False
    if num == 2:
        return True
    if num % 2 == 0:
        return False

    limit = math.isqrt(num)
    for divisor in range(3, limit + 1, 2):
        if num % divisor == 0:
            return False
    return True


def primes_in_range_generator(start: int, end: int) -> Iterator[int]:
    if isinstance(start, bool) or not isinstance(start, int):
        raise TypeError("Начало диапазона должно быть целым числом")
    
    if isinstance(end, bool) or not isinstance(end, int):
        raise TypeError("Конец диапазона должен быть целым числом")
    
    if start > end:
        raise ValueError("Начало диапазона не может быть больше конца")

    current = max(2, start)
    for num in range(current, end + 1):
        if _is_prime(num):
            yield num

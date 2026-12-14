import random


def _numbers_in_range(size, low, high, seed):
    rng = random.Random(seed)
    numbers = []
    for _ in range(size):
        numbers.append(rng.randint(low, high))
    return numbers


def random_numbers(size, seed=None):
    return _numbers_in_range(size, -size, size, seed)


def sorted_numbers(size, seed=None):
    return list(range(size))


def reverse_numbers(size, seed=None):
    return sorted_numbers(size)[::-1]


def _swap_neighbors(numbers, rng, swaps=100):
    if len(numbers) < 2:
        return

    for _ in range(swaps):
        left = rng.randrange(len(numbers) - 1)
        right = left + 1
        numbers[left], numbers[right] = numbers[right], numbers[left]


def nearly_sorted_numbers(size, seed=None):
    numbers = sorted_numbers(size)
    rng = random.Random(seed)
    _swap_neighbors(numbers, rng, swaps=max(1, size // 20))
    return numbers


def duplicate_numbers(size, seed=None):
    rng = random.Random(seed)
    repeats = []
    remaining = size
    minimum = max(1, size // 10)
    maximum = max(1, size // 3)

    while remaining > 0:
        count = min(rng.randint(minimum, maximum), remaining)
        repeats.append(count)
        remaining -= count

    values = []
    for _ in repeats:
        values.append(rng.randint(-size, size))

    numbers = []
    for value, count in zip(values, repeats):
        numbers.extend([value] * count)

    _swap_neighbors(numbers, rng, swaps=size * 10)
    return numbers

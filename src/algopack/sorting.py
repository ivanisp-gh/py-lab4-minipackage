def _check_list(numbers):
    error = "Ожидается список целых чисел"
    if not isinstance(numbers, list):
        raise TypeError(error)
    for number in numbers:
        if type(number) is not int:
            raise TypeError(error)


def _same_value(value):
    return value


def _get_key(numbers, key):
    if key is None:
        _check_list(numbers)
        return _same_value
    if not isinstance(numbers, list):
        raise TypeError("Ожидается список")
    if type(key) is int:
        return lambda item: item[key]
    if not callable(key):
        raise TypeError("key должен быть индексом или функцией")
    return key


def insertion_sort(numbers, key=None):
    key = _get_key(numbers, key)
    result = numbers[:]

    for index in range(1, len(result)):
        position = index
        while position > 0:
            previous = position - 1
            if not key(result[position]) < key(result[previous]):
                break
            result[previous], result[position] = result[position], result[previous]
            position = previous

    return result


def _merge(left, right, key):
    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if not key(right[j]) < key(left[i]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    return result + left[i:] + right[j:]


def _split_and_sort(numbers, key):
    if len(numbers) < 2:
        return numbers

    middle = len(numbers) // 2
    left = _split_and_sort(numbers[:middle], key)
    right = _split_and_sort(numbers[middle:], key)
    return _merge(left, right, key)


def merge_sort(numbers, key=None):
    key = _get_key(numbers, key)
    return _split_and_sort(numbers[:], key)

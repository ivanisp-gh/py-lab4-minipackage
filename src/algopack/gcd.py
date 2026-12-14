def _check_arguments(a, b):
    if type(a) is not int or type(b) is not int:
        raise TypeError("НОД принимает два целых числа")


def gcd_iter(a, b):  # итеративный
    _check_arguments(a, b)
    a = abs(a)
    b = abs(b)

    while b > 0:
        remainder = a % b
        a = b
        b = remainder

    return a


def _euclid(a, b):
    if b == 0:
        return a
    return _euclid(b, a % b)


def gcd_rec(a, b):  # рекурсивный
    _check_arguments(a, b)
    return _euclid(abs(a), abs(b))

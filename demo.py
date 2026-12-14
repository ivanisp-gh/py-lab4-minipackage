from src.algopack.datasets import random_numbers
from src.algopack.gcd import gcd_iter, gcd_rec
from src.algopack.sorting import insertion_sort, merge_sort
from src.algopack.stack import Stack


if __name__ == "__main__":
    a = 48
    b = 18
    print("Числа для НОД:", a, b)
    print("Цикл:", gcd_iter(a, b))
    print("Рекурсия:", gcd_rec(a, b))

    numbers = random_numbers(6, seed=42)
    print("\nЧисла для сортировки:", numbers)
    print("Вставки:", insertion_sort(numbers))
    print("Слияние:", merge_sort(numbers))

    people = [("Вера", 2), ("Борис", 1), ("Аня", 2)]
    print("\nЗаписи до сортировки:", people)
    print("Вставки по баллам (key=1):", insertion_sort(people, key=1))
    print("Слияние по баллам (lambda):", merge_sort(people, key=lambda person: person[1]))

    stack = Stack()
    stack.push("первый")
    stack.push("второй")
    print("\nВерх стека:", stack.last_el())
    print("Размер:", len(stack))
    print("Извлекли:", stack.pop())
    print("Остались элементы:", bool(stack))

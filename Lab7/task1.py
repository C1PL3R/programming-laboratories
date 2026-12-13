"""
create_odd_numbers_list - формує початковий список непарних чисел від 1 до n - 1.
get_lucky_numbers - відсіює числа зі списку непарних за алгоритмом решета щасливих чисел.
amazing_output - форматує список чисел у вирівняну по правому краю таблицю (по 5 у рядку).
lucky_numbers - об'єднує генерацію, обчислення та форматування щасливих чисел для заданого N.
"""

import doctest


def create_odd_numbers_list(n: int) -> list:
    """Формує список усіх натуральних непарних чисел, менших за n.

    >>> create_odd_numbers_list(0)
    []
    >>> create_odd_numbers_list(1)
    []
    >>> create_odd_numbers_list(2)
    [1]
    >>> create_odd_numbers_list(10)
    [1, 3, 5, 7, 9]
    >>> create_odd_numbers_list(15)
    [1, 3, 5, 7, 9, 11, 13]
    """
    return [i for i in range(1, n, 2)]


def get_lucky_numbers(odd_numbers_list: list[int]) -> list[int]:
    """Відсіює непарні числа за правилом решета для отримання щасливих чисел.

    >>> get_lucky_numbers([])
    []
    >>> get_lucky_numbers([1])
    [1]
    >>> get_lucky_numbers([1, 3])
    [1, 3]
    >>> get_lucky_numbers([1, 3, 5, 7, 9])
    [1, 3, 7, 9]
    >>> get_lucky_numbers([1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25])
    [1, 3, 7, 9, 13, 15, 21, 25]
    """
    i = 1
    while i < len(odd_numbers_list):
        step = odd_numbers_list[i]
        if step > len(odd_numbers_list):
            break
        del odd_numbers_list[step-1 :: step]
        i += 1
    return odd_numbers_list


def amazing_output(lst: list[int], n: int) -> str:
    """Форматує список чисел у рядок по 5 елементів з вирівнюванням по правому краю.

    >>> amazing_output([], 10)
    ''
    >>> amazing_output([1], 5)
    '1  '
    >>> amazing_output([1], 100)
    '  1  '
    >>> amazing_output([1, 3, 7, 9, 13], 20)
    ' 1   3   7   9  13  \\n\\n'
    >>> amazing_output([1, 3, 7, 9, 13, 15], 100)
    '  1    3    7    9   13  \\n\\n 15  '
    """
    formatted_text = ""
    counter = 0

    for el in lst:
        space_len = len(str(n)) - len(str(el))
        formatted_text += " " * space_len + str(el)
        formatted_text += "  "
        counter += 1
        if counter % 5 == 0:
                formatted_text += "\n\n"

    return formatted_text


def lucky_numbers(N: int) -> str | None:
    """Обчислює всі щасливі числа, менші за N, та повертає їх у відформатованому вигляді.

    >>> lucky_numbers(-5) is None
    True
    >>> lucky_numbers(0) is None
    True
    >>> lucky_numbers(1)
    ''
    >>> lucky_numbers(2)
    '1  '
    >>> lucky_numbers(15)
    ' 1   3   7   9  13  \\n\\n'
    """
    if N > 0:
        unlucky_list = create_odd_numbers_list(N)
        lucky_lst = get_lucky_numbers(unlucky_list)
        return amazing_output(lucky_lst, N)
    return None


if __name__ == '__main__':
    doctest.testmod()

    N = int(input("Введіть бажану довжину списка: "))
    lucky_num = lucky_numbers(N)
    print(lucky_num)

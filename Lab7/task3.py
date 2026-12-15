"""
matrix_size_splited - розбирає рядок із розмірами двох матриць у список кортежів.
input_single_matrix - зчитує з клавіатури одну матрицю заданого розміру з перевіркою кількості елементів.
get_matrix - зчитує дві матриці за їхніми розмірами.
matrix_produce - обчислює добуток двох матриць або повертає None, якщо множення неможливе.
get_saddle_points - знаходить індекси сідлових точок матриці.
get_special_elements - знаходить індекси особливих елементів матриці.
matrix_print - керує процесом обробки даних і формує фінальний текстовий результат.
"""

import doctest


def matrix_size_splited(size_matrix: str) -> list[tuple[int, int]] | None:
    """Розбирає рядок формату 'MxN, KxL' у список із двох кортежів (рядки, стовпці).

    >>> matrix_size_splited("") is None
    Вкажіть розмірність 2 матриць
    True
    >>> matrix_size_splited("2x3") is None
    Замало розмірів: зараз 1, а має бути 2
    True
    >>> matrix_size_splited("2x3, 3x2")
    [(2, 3), (3, 2)]
    >>> matrix_size_splited("1x2, 2x3, 3x4")
    Кількість розмірів матриці більша 2, тому залишено перші 2
    [(1, 2), (2, 3)]
    >>> matrix_size_splited("0x2, 2x1") is None
    Некоректні розміри матриць (мають бути два додатні числа через 'x')
    True
    """
    if not size_matrix.strip():
        print("Вкажіть розмірність 2 матриць")
        return None

    raw_parts = [x.strip().split("x") for x in size_matrix.split(",") if x.strip()]

    try:
        parsed_sizes = [
            (int(pair[0]), int(pair[1]))
            for pair in raw_parts
            if len(pair) == 2 and int(pair[0]) > 0 and int(pair[1]) > 0
        ]
    except ValueError:
        print("Некоректний формат розмірів! Використовуйте формат '1x2, 2x1'")
        return None

    if len(parsed_sizes) != len(raw_parts):
        print("Некоректні розміри матриць (мають бути два додатні числа через 'x')")
        return None

    if len(parsed_sizes) > 2:
        print("Кількість розмірів матриці більша 2, тому залишено перші 2")
        return parsed_sizes[:2]
    if len(parsed_sizes) < 2:
        print(f"Замало розмірів: зараз {len(parsed_sizes)}, а має бути 2")
        return None

    return parsed_sizes


def input_single_matrix(rows: int, columns: int, name: str = "") -> list[list[int]]:
    """Зчитує з клавіатури одну матрицю розміру rows x columns із перевіркою кількості елементів."""
    elements = []
    i = 1
    label = f" {name}" if name else ""

    while len(elements) < rows:
        raw = input(f"Введіть через пробіл елементи {i} рядка матриці{label} ({rows}x{columns}): ").strip()
        try:
            row = [int(el) for el in raw.split()]
        except ValueError:
            print("Помилка: вводьте лише цілі числа!")
            continue

        if len(row) < columns:
            print(f"Елементів замало ({len(row)} із {columns})! Введіть рядок ще раз.")
            continue
        if len(row) > columns:
            print(f"Елементів забагато! Тому додаються перші {columns}")
            row = row[:columns]

        elements.append(row)
        i += 1

    return elements


def get_matrix(size_matrix_list: list[tuple[int, int]]) -> tuple[list[list[int]], list[list[int]]]:
    """Зчитує дві матриці з клавіатури за списком їхніх розмірів."""
    matrix1 = input_single_matrix(size_matrix_list[0][0], size_matrix_list[0][1], "A")
    matrix2 = input_single_matrix(size_matrix_list[1][0], size_matrix_list[1][1], "B")
    return matrix1, matrix2


def matrix_produce(matrix1: list[list[int]], matrix2: list[list[int]]) -> list[list[int]] | None:
    """Обчислює добуток двох матриць, якщо кількість стовпців першої дорівнює кількості рядків другої.

    >>> matrix_produce([], [[1, 2]]) is None
    True
    >>> matrix_produce([[1, 2], [3, 4]], [[5, 6], [7, 4]])
    [[19, 14], [43, 34]]
    >>> matrix_produce([[1, 2, 3]], [[4], [5], [6]])
    [[32]]
    >>> matrix_produce([[1, 2]], [[3, 4]]) is None
    True
    >>> matrix_produce([[1, 0], [0, 1]], [[7, 8], [9, 10]])
    [[7, 8], [9, 10]]
    """
    if not matrix1 or not matrix2 or not matrix1[0] or not matrix2[0]:
        return None

    matrix_product_result = []
    if len(matrix1[0]) == len(matrix2):
        for i in range(0, len(matrix1)):
            cij_list = []
            for j in range(0, len(matrix2[0])):
                cij = 0
                for k in range(0, len(matrix2)):
                    cij += matrix1[i][k] * matrix2[k][j]
                cij_list.append(cij)
            matrix_product_result.append(cij_list)
        return matrix_product_result
    else:
        return None


def get_saddle_points(matrix: list[list[int]]) -> list[tuple[int, int]]:
    """Знаходить індекси сідлових точок матриці (найменших у рядку і найбільших у стовпчику).

    >>> get_saddle_points([])
    []
    >>> get_saddle_points([[5]])
    [(0, 0)]
    >>> get_saddle_points([[19, 14], [43, 34]])
    [(1, 1)]
    >>> get_saddle_points([[1, 2, 3], [4, 5, 6]])
    [(1, 0)]
    >>> get_saddle_points([[1, 2], [2, 1]])
    []
    """
    if not matrix or not matrix[0]:
        return []

    row_min = [min(row) for row in matrix]
    column_max = [max(row) for row in zip(*matrix)]

    result = [
        (i, j)
        for i in range(len(matrix))
        for j in range(len(matrix[0]))
        if matrix[i][j] == row_min[i] and matrix[i][j] == column_max[j]
    ]

    return result


def get_special_elements(matrix: list[list[int]]) -> list[tuple[int, int]]:
    """Знаходить індекси особливих елементів матриці.

    >>> get_special_elements([])
    []
    >>> get_special_elements([[5]])
    [(0, 0)]
    >>> get_special_elements([[1, 2, 3], [4, 5, 6]])
    [(1, 0), (1, 1), (1, 2)]
    >>> get_special_elements([[19, 14], [43, 34]])
    []
    >>> get_special_elements([[1, 5, 3], [2, 10, 12]])
    [(1, 0), (1, 1), (1, 2)]
    """
    if not matrix or not matrix[0]:
        return []

    result = []
    column_sum = [sum(col) for col in zip(*matrix)]

    for i in range(0, len(matrix)):
        for j in range(0, len(matrix[0])):
            if (2 * matrix[i][j] > column_sum[j] and
                    all(el < matrix[i][j] for el in matrix[i][:j]) and
                    all(el > matrix[i][j] for el in matrix[i][j + 1:])):
                result.append((i, j))

    return result


def matrix_print(size_matrix_input: str) -> str:
    """Координує розбір розмірів, введення матриць, їх множення та формування відповіді."""
    size_matrix = matrix_size_splited(size_matrix_input)
    if size_matrix is None:
        return ""

    matrixA, matrixB = get_matrix(size_matrix)
    matrixC = matrix_produce(matrixA, matrixB)

    if matrixC is not None:
        produce_result = "а) Добуток AxB:\n"
        for row in matrixC:
            produce_result += " ".join(map(str, row)) + "\n"
        target_matrix = matrixC
        info_result = "Пункти б) і в) застосовано до матриці AxB:\n"
    else:
        produce_result = "а) Добуток AxB: множення неможливе!\n"
        target_matrix = matrixA
        info_result = "Пункти б) і в) застосовано до матриці A:\n"

    saddle_points = get_saddle_points(target_matrix)
    special_elements = get_special_elements(target_matrix)

    saddle_points_result = f"б) сідлові точки (i, j): {saddle_points if saddle_points else 'немає'}\n"
    special_elements_result = f"в) особливі елементи (i, j): {special_elements if special_elements else 'немає'}"

    return produce_result + info_result + saddle_points_result + special_elements_result


if __name__ == "__main__":
    doctest.testmod()

    size_matrix_input = input("Введіть розмір 2 матриць '1x2, 2x1' -> x - англ: ").strip()
    print(matrix_print(size_matrix_input))

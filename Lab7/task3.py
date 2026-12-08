def matrix_size_splited(size_matrix) -> list[tuple[int, int]]| None:
    size_matrix = [x.split("x") for x in size_matrix.split(", ")]

    if not size_matrix:
        print("Вкажіть розмірніть 2 матриць")
        return None
    size_matrix = [int(el) for x in size_matrix for el in x]
    size_matrix = [(size_matrix[i], size_matrix[i + 1]) for i in range(0, len(size_matrix), 2)]

    if len(size_matrix) > 2:
        print("Кількість розмірів матриці більша 2, тому залишено перші 2")
        return size_matrix[:2]
    elif len(size_matrix) < 2:
        print(f"Замало розмірів: зараз {len(size_matrix)}, а має бути 2")
        return None

    return size_matrix

def get_matrix(size_matrix_list: list[tuple[int, int]]) -> tuple[list[int], list[int]]:
    elememts_of_matrix1 = []
    i1 = 1
    while len(elememts_of_matrix1) < size_matrix_list[0][0]:
        row = input(f"Введіть через пробіл елементи {i1} рядка матриці {size_matrix_list[0][0]}x{size_matrix_list[0][1]}: ").strip()
        row = [int(el) for el in row.split(" ")]
        if len(row) != size_matrix_list[0][0]:
            print(f"Елементів забагато! Тому додаються перші {size_matrix_list[0][0]}")
        elememts_of_matrix1.append((row[:size_matrix_list[0][0]]))
        i1 += 1

    elememts_of_matrix2 = []
    i2 = 1
    while len(elememts_of_matrix2) < size_matrix_list[1][0]:
        row = input(f"Введіть через пробіл елементи {i2} рядка матриці {size_matrix_list[1][0]}x{size_matrix_list[1][1]}: ").strip()
        row = [int(el) for el in row.split(" ")]
        if len(row) != size_matrix_list[1][0]:
            print(f"Елементів забагато! Тому додаються перші {size_matrix_list[1][0]}")
        elememts_of_matrix2.append((row[:size_matrix_list[1][0]]))
        i2 += 1

    return elememts_of_matrix1, elememts_of_matrix2

def matrix_produce(matrix1: list[list[int]], matrix2: list[list[int]]) -> list[list[int]]:
    for row1, row2 in zip(matrix1, matrix2):
        pass


size_matrix_input = input("Введіть розмір 2 матриць '1x2, 2x1' -> x - англ: ").strip()
size_matrix = matrix_size_splited(size_matrix_input)

matrix1, matrix2 = get_matrix(size_matrix)
print(matrix1, matrix2)
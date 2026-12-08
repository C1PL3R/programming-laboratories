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


def matrix_produce(matrix1: list[list[int]], matrix2: list[list[int]],
                   size_matrix: list[tuple[int, int]]) -> list[list[int]] | None:
    matrix_product_result = []
    if size_matrix[0][1] == size_matrix[1][0]:
        for i in range(0, size_matrix[0][0]):
            cij_list = []
            for j in range(0, size_matrix[1][1]):
                cij = 0
                for k in range(0, size_matrix[0][1]):
                    cij += matrix1[i][k] * matrix2[k][j]
                cij_list.append(cij)
            matrix_product_result.append(cij_list)
        return matrix_product_result
    else:
        print("Множення неможливе!")
        return None


def get_saddle_points(matrix):
    result = []
    row_min = [min(row) for row in matrix]
    column_max = [max(row) for row in zip(*matrix)]
    for i in range(0, len(matrix)):
        for j in range(0, len(matrix[0])):
            if matrix[i][j] == row_min[i] and matrix[i][j] == column_max[j]:
                result.append((i, j))
    return result


def get_special_elements(matrix):
    result = []
    column_sum = [sum(col) for col in zip(*matrix)]
    for i in range(0, len(matrix)):
        for j in range(0, len(matrix[0])):
            if 2 * matrix[i][j] > column_sum[j]:
                result.append((i, j))


size_matrix_input = input("Введіть розмір 2 матриць '1x2, 2x1' -> x - англ: ").strip()
size_matrix = matrix_size_splited(size_matrix_input)

matrixA, matrixB = get_matrix(size_matrix)

matrixC = matrix_produce(matrix1=matrixA,
                         matrix2=matrixB,
                         size_matrix=size_matrix)

print("а) Добуток AxB:")
for row in matrixC:
    print(*row)

saddle_points = get_saddle_points(matrixC)
special_elements = get_special_elements(matrixC)

print(f"б) сідлові точки (i, j): {saddle_points if saddle_points else 'немає'}")
print(f"в) особливі елементи (i, j): {special_elements if special_elements else 'немає'}")

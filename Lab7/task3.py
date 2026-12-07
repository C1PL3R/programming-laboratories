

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

def get_matrix(matrix_elements: str, size_matrix: list[tuple[int, int]]) -> list[tuple]:
    print(matrix_elements_input.split(", "))

size_matrix_input = input("Введіть розмір 2 матриць '1x2, 2x1' -> x - англ: ").strip()
size_matrix = matrix_size_splited("2x2, 2x2")
print(size_matrix)

print("Приклад введення: (1, 2, 3, 4), (5, 6, 7, 8)")
matrix_elements_input = input("Введіть елементи матриці через пробіл (лишні елементи ігноруються, тих, яких не хватає - 0): ").strip()
matrix = get_matrix("(1, 2, 3, 4), (5, 6, 7, 8)", "[(2, 2), (2, 2)]")
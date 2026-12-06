import math
from itertools import combinations
import doctest


def split_points(unformatted_point: str) -> list[tuple] | None:
    """Split unformatted points into a list of tuples"""
    points_list = unformatted_point.split(", ")
    formatted_points_list = []
    if len(points_list) >= 3:
        for point in points_list:
            try:
                formatted_point = point.split(" ")
                x = formatted_point[0]
                y = formatted_point[1]
                z = formatted_point[2]
                if len(formatted_point) > 3:
                    print("!!! УВАГА !!!")
                    print(f"Ваші точки ({point}) будуть записані як: ({x}, {y}, {z})")
                formatted_points_list.append((int(x), int(y), int(z)))
            except (IndexError, ValueError):
                print("Введіть точки згідно формату!")
                return None

        if formatted_points_list is not None:
            return formatted_points_list
    else:
        print(f"Введіть БІЛЬШЕ точок у вас {len(points_list)}, а має бути 3 і більше")
        return None


def calculate_distance(cor1, cor2, without_sqrt=False, round_dist=2) -> float:
    """Calculate the distance between two points"""
    distance = (cor1[0] - cor2[0]) ** 2 + (cor1[1] - cor2[1]) ** 2 + (cor1[2] - cor2[2]) ** 2
    if not without_sqrt:
        distance = math.sqrt(distance)
    return round(distance, round_dist)


def get_coordinates_combinates(coordinates_list: list[tuple[int, int, int]] | None, count) -> list[tuple] | None:
    if coordinates_list is None:
        return None
    return list(combinations(coordinates_list, count))


def get_max_distance(coordinate_pairs: list[tuple]) -> tuple[float, tuple[tuple, tuple]]:
    """Calculate the max distance between two points"""
    distance_list = []
    for cor1, cor2 in coordinate_pairs:
        distance = calculate_distance(cor1, cor2)
        distance_list.append((distance, (cor1, cor2)))
    return max(distance_list)


def is_collinear(cor1: tuple, cor2: tuple, cor3: tuple) -> bool:
    """Check if three points are collinear"""
    v1 = [x2 - x1 for x1, x2 in zip(cor1, cor2)]
    v2 = [x3 - x1 for x1, x3 in zip(cor1, cor3)]

    return (
        v1[0] * v2[1] == v1[1] * v2[0]
        and v1[1] * v2[2] == v1[2] * v2[1]
        and v1[0] * v2[2] == v1[2] * v2[0]
    )


def get_count_degenerate_triples(coordinate_triples: list[tuple]) -> int:
    """Calculate the count of degenerate triples"""
    count_degenerate = 0
    for cor1, cor2, cor3 in coordinate_triples:
        if is_collinear(cor1, cor2, cor3):
            count_degenerate += 1
    return count_degenerate


def get_right_triangle(coordinate_triples: list[tuple]) -> list[tuple]:
    right_triangles = []
    for cor1, cor2, cor3 in coordinate_triples:
        if not is_collinear(cor1, cor2, cor3):
            a = calculate_distance(cor1, cor2, without_sqrt=True)
            b = calculate_distance(cor2, cor3, without_sqrt=True)
            c = calculate_distance(cor3, cor1, without_sqrt=True)
            a, b, c = sorted([a, b, c])
            if c == a + b:
                right_triangles.append((cor1, cor2, cor3))
    return right_triangles


def get_right_angle(triangle: tuple[tuple, tuple, tuple] | None) -> tuple | None:
    if triangle is None:
        return None

    cor1, cor2, cor3 = triangle

    ab = (cor2[0] - cor1[0], cor2[1] - cor1[1], cor2[2] - cor1[2])
    ac = (cor3[0] - cor1[0], cor3[1] - cor1[1], cor3[2] - cor1[2])
    if ab[0] * ac[0] + ab[1] * ac[1] + ab[2] * ac[2] == 0:
        return cor1

    ba = (cor1[0] - cor2[0], cor1[1] - cor2[1], cor1[2] - cor2[2])
    bc = (cor3[0] - cor2[0], cor3[1] - cor2[1], cor3[2] - cor2[2])
    if ba[0] * bc[0] + ba[1] * bc[1] + ba[2] * bc[2] == 0:
        return cor2

    return cor3


def get_planar_rectangle(coordinate_quadruples:
list[tuple[tuple, tuple, tuple, tuple]] | None) -> list[tuple[tuple, float, float]]:
    planar_rectangles = []
    if coordinate_quadruples is None:
        return []

    for cor1, cor2, cor3, cor4 in coordinate_quadruples:
        sq_dists = sorted([
            calculate_distance(cor1, cor2, without_sqrt=True),
            calculate_distance(cor1, cor3, without_sqrt=True),
            calculate_distance(cor1, cor4, without_sqrt=True),
            calculate_distance(cor2, cor3, without_sqrt=True),
            calculate_distance(cor2, cor4, without_sqrt=True),
            calculate_distance(cor3, cor4, without_sqrt=True),
        ])

        if (
            sq_dists[0] > 0
            and sq_dists[0] == sq_dists[1]
            and sq_dists[2] == sq_dists[3]
            and sq_dists[4] == sq_dists[5]
            and sq_dists[0] + sq_dists[2] == sq_dists[4]
        ):
            side_a = math.sqrt(sq_dists[0])
            side_b = math.sqrt(sq_dists[2])
            area, perimeter = get_area_and_perimeter_of_rectangle(side_a, side_b)
            planar_rectangles.append(((cor1, cor2, cor3, cor4), round(area, 2), round(perimeter, 2)))

    return planar_rectangles


def get_area_and_perimeter_of_rectangle(ab, ac) -> tuple[float | int, float | int]:
    return ab*ac, 2*(ab + ac)


def mode_a(coordinates: str) -> None:
    """
    >> mode_a("0 0 0, 1 1 1, 2 2 2")
    максимальна відстань дорівнює 3.46 (між (0, 0, 0) і (2, 2, 2));
    к-сть вироджених трійок: 1;
    прямокутних трикутників немає;
    прямокутників немає;

    >>> mode_a("0 0 0, 3 0 0, 0 4 0")
    максимальна відстань дорівнює 5.0 (між (3, 0, 0) і (0, 4, 0));
    вироджених трійок немає;
    прямокутних трикутників: 1:
    ((0, 0, 0), (3, 0, 0), (0, 4, 0)) з прямим кутом у точці: (0, 0, 0);
    прямокутників немає;

    >>> mode_a("0 0 0, -3 0 0, 0 -4 0")
    максимальна відстань дорівнює 5.0 (між (-3, 0, 0) і (0, -4, 0));
    вироджених трійок немає;
    прямокутних трикутників: 1:
    ((0, 0, 0), (-3, 0, 0), (0, -4, 0)) з прямим кутом у точці: (0, 0, 0);
    прямокутників немає;

    >>> mode_a("0 0 0, 0 0 0, 0 0 0, 0 0 0, 0 0 0")
    максимальна відстань дорівнює 0.0 (між (0, 0, 0) і (0, 0, 0));
    к-сть вироджених трійок: 10;
    прямокутних трикутників немає;
    прямокутників немає;

    >>> mode_a("1 4 -2, 7 7 -2, 3 3 0, 5 8 -4, 4 2 2, 9 6 0")
    максимальна відстань дорівнює 8.54 (між (5, 8, -4) і (4, 2, 2));
    к-сть вироджених трійок: 1;
    прямокутних трикутників: 6:
    ((1, 4, -2), (7, 7, -2), (3, 3, 0)) з прямим кутом у точці: (3, 3, 0);
    ((1, 4, -2), (7, 7, -2), (5, 8, -4)) з прямим кутом у точці: (5, 8, -4);
    ((1, 4, -2), (3, 3, 0), (5, 8, -4)) з прямим кутом у точці: (1, 4, -2);
    ((1, 4, -2), (5, 8, -4), (9, 6, 0)) з прямим кутом у точці: (5, 8, -4);
    ((7, 7, -2), (3, 3, 0), (5, 8, -4)) з прямим кутом у точці: (7, 7, -2);
    ((7, 7, -2), (3, 3, 0), (9, 6, 0)) з прямим кутом у точці: (7, 7, -2);
    к-сть плоских прямокутників: 2:
    ((1, 4, -2), (7, 7, -2), (3, 3, 0), (5, 8, -4)) з площею 18.0 та периметром 18.0;
    ((7, 7, -2), (3, 3, 0), (5, 8, -4), (9, 6, 0)) з площею 18.0 та периметром 18.0;

    >>> mode_a("0 0 0")
    Введіть БІЛЬШЕ точок у вас 1, а має бути 3 і більше
    >>> mode_a("")
    Введіть БІЛЬШЕ точок у вас 1, а має бути 3 і більше
    """
    coordinates_list = split_points(coordinates)

    pairs_of_coordinates = get_coordinates_combinates(coordinates_list, 2)
    triple_of_coordinates = get_coordinates_combinates(coordinates_list, 3)
    quadruples_points = get_coordinates_combinates(coordinates_list, 4)

    if ((pairs_of_coordinates is not None) and
            (triple_of_coordinates is not None) and
            (quadruples_points is not None)):
        max_distance = get_max_distance(pairs_of_coordinates)

        count_degenerate_triple = get_count_degenerate_triples(triple_of_coordinates)

        right_triangles = get_right_triangle(triple_of_coordinates)

        if count_degenerate_triple == 0:
            text_count_degenerate_triple = "вироджених трійок немає;"
        else:
            text_count_degenerate_triple = f"к-сть вироджених трійок: {count_degenerate_triple};"

        print(f"максимальна відстань дорівнює {max_distance[0]} (між {max_distance[1][0]} і {max_distance[1][1]});")
        print(text_count_degenerate_triple)

        if not right_triangles:
            print("прямокутних трикутників немає;")
        else:
            print(f"прямокутних трикутників: {len(right_triangles)}:")
            for triangle in right_triangles:
                right_angle = get_right_angle(triangle)
                print(f"{triangle} з прямим кутом у точці: {right_angle};")
        planar_rectangles = get_planar_rectangle(quadruples_points)

        if not planar_rectangles:
            print("прямокутників немає;")
        else:
            print(f"к-сть плоских прямокутників: {len(planar_rectangles)}:")
            for rect_coords, area, perimeter in planar_rectangles:
                print(f"{rect_coords} з площею {area} та периметром {perimeter};")


def convert_digits_to_coordinate(digits_str: str) -> list[tuple[int, int, int]] | None:
    try:
        n1, n2, m1, m2 = [int(x) for x in digits_str.split()]
    except ValueError:
        return None
    else:
        if not (n2 > n1 and m2 > m1):
            return None

        n_list = [(k, -(k ** 2), k ** 3) for k in range(n1, n2 + 1)]
        m_list = [(-(p ** 3), p ** 2, -p) for p in range(m1, m2 + 1)]

        return n_list + m_list


def mode_b(digits: str) -> None:
    coordinates_list = convert_digits_to_coordinate(digits)
    if coordinates_list is None:
        print("Введіть коректні дані згідно формату!")
        return

    pairs_of_coordinates = get_coordinates_combinates(coordinates_list, 2)
    triple_of_coordinates = get_coordinates_combinates(coordinates_list, 3)
    quadruples_points = get_coordinates_combinates(coordinates_list, 4)

    cor_distance_list = []
    for cor in coordinates_list:
        distance = calculate_distance(cor, (0, 0, 0), round_dist=4)
        cor_distance_list.append((cor, distance))

    cor_distance_list_sorted = sorted(cor_distance_list, key=lambda x: x[1])
    print("Точки, відсортовані за відстанню до початку координат:")
    for cor, dist in cor_distance_list_sorted:
        print(f"   {str(cor):<18} відстань = {dist:.4f}")

    cor_max_distance_list = []
    for cor1, cor2 in pairs_of_coordinates:
        distance = calculate_distance(cor1, cor2, round_dist=4)
        cor_max_distance_list.append(((cor1, cor2), distance))

    pair_distance_sorted = sorted(cor_max_distance_list, key=lambda x: x[1])
    if pair_distance_sorted:
        (p1, p2), max_dist = pair_distance_sorted[-1]
        print(f"\nПара точок з максимальною відстанню: {p1} і {p2}")
        print(f"Відстань: {max_dist:.4f}")

    count_degenerate_triple = get_count_degenerate_triples(triple_of_coordinates)
    print(f"\nВироджених (колінеарних) трійок: {count_degenerate_triple}")

    right_triangles = get_right_triangle(triple_of_coordinates)
    print(f"Прямокутних трикутників знайдено: {len(right_triangles)}")
    for triangle in right_triangles:
        p1, p2, p3 = triangle
        right_vertex = get_right_angle(triangle)
        print(f"   {p1} , {p2} , {p3}   прямий кут у {right_vertex}")

    planar_rectangles = get_planar_rectangle(quadruples_points)
    print(f"\nПлоских прямокутників знайдено: {len(planar_rectangles)}")
    for (p1, p2, p3, p4), area, perimeter in planar_rectangles:
        print(f"   {p1} , {p2} , {p3} , {p4}   S = {area:.3f}, P = {perimeter:.3f}")

    if planar_rectangles:
        (p1, p2, p3, p4), max_area, _ = max(planar_rectangles, key=lambda x: x[1])
        print(f"Найбільший за площею: {p1} , {p2} , {p3} , {p4}, S = {max_area:.3f}")


def mode_c():
    pass

if __name__ == "__main__":
    # doctest.testmod()


    while True:
        choose_mode = input("Обріть режим (a, b, c, пустий рядок - вихід): ")

        if choose_mode.lower() in ["a", "ф"]:
            input_placeholder_a = "Введіть точки у тривимірному просторі (у форматі 'X1 Y1 Z1, X2 Y2 Z2, X3 Y3 Z3'): "
            coordinates_input_mode_a = input(input_placeholder_a).strip()
            mode_a(coordinates_input_mode_a)
        elif choose_mode.lower() in ["b", "и"]:
            input_placeholder_b = "Введіть точки у тривимірному просторі (у форматі 'n1 n2 m1 m2' n2 > n1 і m2 > m1): "
            coordinates_input_mode_b = input(input_placeholder_b).strip()
            mode_b(coordinates_input_mode_b)
        elif choose_mode.lower() in ["c", "с"]: #латинська c та українська с
            mode_c()
        else:
            break
"""
split_points - розбиває рядок із координатами на список цілочисельних кортежів точок.
calculate_distance - обчислює відстань (або її квадрат) між двома точками в 3D-просторі.
get_coordinates_combinates - генерує всі комбінації точок заданої довжини.
get_max_distance - знаходить пару точок із максимальною відстанню між ними.
is_collinear - перевіряє, чи лежать три точки на одній прямій (колінеарність).
get_count_degenerate_triples - підраховує кількість колінеарних трійок точок.
get_right_triangle - знаходить усі трійки точок, що утворюють прямокутний трикутник.
get_right_angle - визначає вершину прямокутного трикутника, у якій є прямий кут.
get_planar_rectangle - знаходить усі четвірки точок, що утворюють плоский прямокутник, та обчислює їх площу й периметр.
convert_digits_to_coordinate - генерує координати точок за заданими діапазонами цілих чисел.
get_area_and_perimeter_of_rectangle - обчислює площу та периметр прямокутника за довжинами двох суміжних сторін.
graph - будує графік залежності прогнозованої та кількості прямокутних трикутників в результаті від N.
"""

import math
from itertools import combinations
import doctest
import matplotlib.pyplot as plt


def split_points(unformatted_point: str) -> list[tuple] | None:
    """Розбиває рядок із координатами на список кортежів (x, y, z).

    >>> split_points("0 0 0, 1 2 3, -4 5 -6")
    [(0, 0, 0), (1, 2, 3), (-4, 5, -6)]
    >>> split_points("10 20 30, 40 50 60, 70 80 90, 1 1 1")
    [(10, 20, 30), (40, 50, 60), (70, 80, 90), (1, 1, 1)]
    >>> split_points("0 0 0, 1 1 1")
    Введіть БІЛЬШЕ точок у вас 2, а має бути 3 і більше
    >>> split_points("")
    Введіть БІЛЬШЕ точок у вас 1, а має бути 3 і більше
    >>> split_points("0 0 0, 1 a 3, 2 2 2")
    Введіть точки згідно формату!
    """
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
    """Обчислює відстань або квадрат відстані між двома точками в 3D-просторі.

    >>> calculate_distance((0, 0, 0), (3, 4, 0))
    5.0
    >>> calculate_distance((0, 0, 0), (0, 0, 0))
    0.0
    >>> calculate_distance((1, 2, 3), (4, 6, 3), without_sqrt=True)
    25
    >>> calculate_distance((-1, -1, -1), (1, 1, 1), round_dist=4)
    3.4641
    >>> calculate_distance((2, -3, 1), (2, -3, -5))
    6.0
    """
    distance = (cor1[0] - cor2[0]) ** 2 + (cor1[1] - cor2[1]) ** 2 + (cor1[2] - cor2[2]) ** 2
    if not without_sqrt:
        distance = math.sqrt(distance)
    return round(distance, round_dist)


def get_coordinates_combinates(coordinates_list: list[tuple[int, int, int]] | None, count) -> list[tuple] | None:
    """Повертає всі комбінації по count елементів зі списку точок.

    >>> get_coordinates_combinates([(0, 0, 0), (1, 0, 0), (0, 1, 0)], 2)
    [((0, 0, 0), (1, 0, 0)), ((0, 0, 0), (0, 1, 0)), ((1, 0, 0), (0, 1, 0))]
    >>> get_coordinates_combinates([(0, 0, 0), (1, 0, 0), (0, 1, 0)], 3)
    [((0, 0, 0), (1, 0, 0), (0, 1, 0))]
    >>> get_coordinates_combinates([(0, 0, 0), (1, 0, 0)], 3)
    []
    >>> get_coordinates_combinates([], 2)
    []
    >>> get_coordinates_combinates(None, 2) is None
    True
    """
    if coordinates_list is None:
        return None
    return list(combinations(coordinates_list, count))


def get_max_distance(coordinate_pairs: list[tuple]) -> tuple[float, tuple[tuple, tuple]]:
    """Знаходить пару точок із максимальною відстанню між ними.

    >>> get_max_distance([((0, 0, 0), (3, 0, 0)), ((0, 0, 0), (0, 4, 0)), ((3, 0, 0), (0, 4, 0))])
    (5.0, ((3, 0, 0), (0, 4, 0)))
    >>> get_max_distance([((0, 0, 0), (0, 0, 0))])
    (0.0, ((0, 0, 0), (0, 0, 0)))
    >>> get_max_distance([((-1, -1, -1), (1, 1, 1)), ((0, 0, 0), (1, 0, 0))])
    (3.46, ((-1, -1, -1), (1, 1, 1)))
    >>> get_max_distance([((1, 2, 3), (1, 2, 13))])
    (10.0, ((1, 2, 3), (1, 2, 13)))
    >>> get_max_distance([((-5, 0, 0), (5, 0, 0)), ((0, -3, 0), (0, 3, 0))])
    (10.0, ((-5, 0, 0), (5, 0, 0)))
    """
    distance_list = []
    for cor1, cor2 in coordinate_pairs:
        distance = calculate_distance(cor1, cor2)
        distance_list.append((distance, (cor1, cor2)))
    return max(distance_list)


def is_collinear(cor1: tuple, cor2: tuple, cor3: tuple) -> bool:
    """Перевіряє, чи лежать три точки на одній прямій (чи є колінеарними).

    >>> is_collinear((0, 0, 0), (1, 1, 1), (2, 2, 2))
    True
    >>> is_collinear((0, 0, 0), (3, 0, 0), (0, 4, 0))
    False
    >>> is_collinear((0, 0, 0), (0, 0, 0), (5, -2, 7))
    True
    >>> is_collinear((1, 2, 3), (2, 4, 6), (-1, -2, -3))
    True
    >>> is_collinear((1, 0, 0), (0, 1, 0), (0, 0, 1))
    False
    """
    v1 = [x2 - x1 for x1, x2 in zip(cor1, cor2)]
    v2 = [x3 - x1 for x1, x3 in zip(cor1, cor3)]

    return (
            v1[0] * v2[1] == v1[1] * v2[0]
            and v1[1] * v2[2] == v1[2] * v2[1]
            and v1[0] * v2[2] == v1[2] * v2[0]
    )


def get_count_degenerate_triples(coordinate_triples: list[tuple]) -> int:
    """Підраховує кількість вироджених (колінеарних) трійок точок.

    >>> get_count_degenerate_triples([((0, 0, 0), (1, 1, 1), (2, 2, 2))])
    1
    >>> get_count_degenerate_triples([((0, 0, 0), (3, 0, 0), (0, 4, 0))])
    0
    >>> get_count_degenerate_triples([])
    0
    >>> get_count_degenerate_triples([((0, 0, 0), (0, 0, 0), (1, 2, 3)), ((0, 0, 0), (2, 4, 6), (3, 6, 9))])
    2
    >>> get_count_degenerate_triples([((1, 0, 0), (0, 1, 0), (0, 0, 1)), ((0, 0, 0), (0, 5, 0), (0, -2, 0))])
    1
    """
    count_degenerate = 0
    for cor1, cor2, cor3 in coordinate_triples:
        if is_collinear(cor1, cor2, cor3):
            count_degenerate += 1
    return count_degenerate


def get_right_triangle(coordinate_triples: list[tuple]) -> list[tuple]:
    """Знаходить усі невироджені трійки точок, що утворюють прямокутний трикутник.

    >>> get_right_triangle([((0, 0, 0), (3, 0, 0), (0, 4, 0))])
    [((0, 0, 0), (3, 0, 0), (0, 4, 0))]
    >>> get_right_triangle([((0, 0, 0), (1, 1, 1), (2, 2, 2))])
    []
    >>> get_right_triangle([((0, 0, 0), (0, 0, 0), (0, 5, 0))])
    []
    >>> get_right_triangle([((0, 0, 0), (2, 0, 0), (1, 3, 0))])
    []
    >>> get_right_triangle([])
    []
    """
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
    """Визначає вершину прямокутного трикутника, у якій міститься прямий кут.

    >>> get_right_angle(((0, 0, 0), (3, 0, 0), (0, 4, 0)))
    (0, 0, 0)
    >>> get_right_angle(((3, 0, 0), (0, 0, 0), (0, 4, 0)))
    (0, 0, 0)
    >>> get_right_angle(((3, 0, 0), (0, 4, 0), (0, 0, 0)))
    (0, 0, 0)
    >>> get_right_angle(((0, 0, 0), (3, 0, 0), (1, 1, 1)))
    (1, 1, 1)
    >>> get_right_angle(None) is None
    True
    """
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
    """Знаходить усі четвірки точок, що утворюють плоский прямокутник.

    >>> get_planar_rectangle([((0, 0, 0), (3, 0, 0), (3, 4, 0), (0, 4, 0))])
    [(((0, 0, 0), (3, 0, 0), (3, 4, 0), (0, 4, 0)), 12.0, 14.0)]
    >>> get_planar_rectangle([((-1, -1, -1), (1, -1, 1), (1, 1, 1), (-1, 1, -1))])
    [(((-1, -1, -1), (1, -1, 1), (1, 1, 1), (-1, 1, -1)), 5.66, 9.66)]
    >>> get_planar_rectangle([((0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1))])
    []
    >>> get_planar_rectangle([((0, 0, 0), (0, 0, 0), (1, 0, 0), (0, 1, 0))])
    []
    >>> get_planar_rectangle(None)
    []
    """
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


def convert_digits_to_coordinate(digits_str: str) -> list[tuple[int, int, int]] | None:
    """Генерує об'єднаний список точок за діапазонами [n1, n2] та [m1, m2].

    >>> convert_digits_to_coordinate("-1 1 -1 1")
    [(-1, -1, -1), (0, 0, 0), (1, -1, 1), (1, 1, 1), (0, 0, 0), (-1, 1, -1)]
    >>> convert_digits_to_coordinate("0 1 0 1")
    [(0, 0, 0), (1, -1, 1), (0, 0, 0), (-1, 1, -1)]
    >>> convert_digits_to_coordinate("2 1 -1 1") is None
    True
    >>> convert_digits_to_coordinate("-1 1 2 2") is None
    True
    >>> convert_digits_to_coordinate("1 2 a 4") is None
    True
    """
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


def get_area_and_perimeter_of_rectangle(ab, ac) -> tuple[float | int, float | int]:
    """Обчислює площу та периметр прямокутника за довжинами двох суміжних сторін.

    >>> get_area_and_perimeter_of_rectangle(3, 4)
    (12, 14)
    >>> get_area_and_perimeter_of_rectangle(5, 5)
    (25, 20)
    >>> get_area_and_perimeter_of_rectangle(0, 10)
    (0, 20)
    >>> get_area_and_perimeter_of_rectangle(2.5, 4.0)
    (10.0, 13.0)
    >>> get_area_and_perimeter_of_rectangle(1, 1)
    (1, 4)
    """
    return ab * ac, 2 * (ab + ac)


def graph(n_list: list[int],
          triangles_list: list[int],
          forecast_list: list[int] | None = None) -> None:
    """Будує графік залежності прогнозованої та фактичної кількості прямокутних трикутників від N."""
    fig, ax = plt.subplots(figsize=(8, 5))

    ax.plot(n_list, triangles_list, marker="s", color="crimson", linewidth=2, label="Прямокутні трикутники (результат)")

    if forecast_list and len(forecast_list) == len(n_list):
        ax.plot(n_list, forecast_list, marker="x", linestyle="--", color="orange", linewidth=2,
                label="Прямокутні трикутники (прогноз)")

    ax.set_title("Залежність геометричних характеристик від N", fontsize=14)
    ax.set_xlabel("Параметр N", fontsize=12)
    ax.set_ylabel("Кількість", fontsize=12)
    ax.set_xticks(n_list)  # щоб на осі X були лише цілі числа 1, 2, 3, 4
    ax.grid(True, linestyle="--", alpha=0.7)
    ax.legend()

    plt.tight_layout()
    plt.show()


def mode_a(coordinates: str) -> None:
    """
    >>> mode_a("0 0 0, 1 1 1, 2 2 2")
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


def mode_b(digits: str) -> None:
    """Генерує точки за формулами, сортує їх та виконує геометричний аналіз (режим б).

    >>> mode_b("-1 1 -1 1")
    Точки, відсортовані за відстанню до початку координат:
       (0, 0, 0)          відстань = 0.0000
       (0, 0, 0)          відстань = 0.0000
       (-1, -1, -1)       відстань = 1.7321
       (1, -1, 1)         відстань = 1.7321
       (1, 1, 1)          відстань = 1.7321
       (-1, 1, -1)        відстань = 1.7321
    <BLANKLINE>
    Пара точок з максимальною відстанню: (1, -1, 1) і (-1, 1, -1)
    Відстань: 3.4641
    <BLANKLINE>
    Вироджених (колінеарних) трійок: 8
    Прямокутних трикутників знайдено: 4
       (-1, -1, -1) , (1, -1, 1) , (1, 1, 1)   прямий кут у (1, -1, 1)
       (-1, -1, -1) , (1, -1, 1) , (-1, 1, -1)   прямий кут у (-1, -1, -1)
       (-1, -1, -1) , (1, 1, 1) , (-1, 1, -1)   прямий кут у (-1, 1, -1)
       (1, -1, 1) , (1, 1, 1) , (-1, 1, -1)   прямий кут у (1, 1, 1)
    <BLANKLINE>
    Плоских прямокутників знайдено: 1
       (-1, -1, -1) , (1, -1, 1) , (1, 1, 1) , (-1, 1, -1)   S = 5.660, P = 9.660
    Найбільший за площею: (-1, -1, -1) , (1, -1, 1) , (1, 1, 1) , (-1, 1, -1), S = 5.660
    >>> mode_b("0 1 0 1")
    Точки, відсортовані за відстанню до початку координат:
       (0, 0, 0)          відстань = 0.0000
       (0, 0, 0)          відстань = 0.0000
       (1, -1, 1)         відстань = 1.7321
       (-1, 1, -1)        відстань = 1.7321
    <BLANKLINE>
    Пара точок з максимальною відстанню: (1, -1, 1) і (-1, 1, -1)
    Відстань: 3.4641
    <BLANKLINE>
    Вироджених (колінеарних) трійок: 4
    Прямокутних трикутників знайдено: 0
    <BLANKLINE>
    Плоских прямокутників знайдено: 0
    >>> mode_b("2 1 -1 1")
    Введіть коректні дані згідно формату!
    >>> mode_b("1 2 a 4")
    Введіть коректні дані згідно формату!
    >>> mode_b("")
    Введіть коректні дані згідно формату!
    """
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


def mode_c(N: int, show_graph=True) -> None:
    """Проводить дослідження для діапазонів [-n, n] (n = 1..N), виводить таблицю та будує графік (режим в).

    >>> mode_c(1, show_graph=False) # doctest: +NORMALIZE_WHITESPACE
      N | точок  | прямокутних трикутників  | прямокутників
      1 | 6      | 4                        | 1
    >>> mode_c(2, show_graph=False) # doctest: +NORMALIZE_WHITESPACE
      N | точок  | прямокутних трикутників  | прямокутників
      1 | 6      | 4                        | 1
      2 | 10     | 4                        | 1
    >>> mode_c(3, show_graph=False) # doctest: +NORMALIZE_WHITESPACE
      N | точок  | прямокутних трикутників  | прямокутників
      1 | 6      | 4                        | 1
      2 | 10     | 4                        | 1
      3 | 14     | 8                        | 1
    >>> mode_c(4, show_graph=False) # doctest: +NORMALIZE_WHITESPACE
      N | точок  | прямокутних трикутників  | прямокутників
      1 | 6      | 4                        | 1
      2 | 10     | 4                        | 1
      3 | 14     | 8                        | 1
      4 | 18     | 8                        | 1
    >>> mode_c(0, show_graph=False) # doctest: +NORMALIZE_WHITESPACE
      N | точок  | прямокутних трикутників  | прямокутників
    """
    n_list = []
    triangles_list = []
    forecast_list = []

    print(f"{'N':>3} | {'точок':<6} | {'прямокутних трикутників':<24} | {'прямокутників':<14}")

    for n in range(1, N + 1):
        m1 = n1 = -n
        m2 = n2 = n
        coordinates_list = convert_digits_to_coordinate(f"{n1} {n2} {m1} {m2}")
        if coordinates_list is None:
            print("Введіть коректні дані згідно формату!")
            return

        triple_of_coordinates = get_coordinates_combinates(coordinates_list, 3)
        quadruples_points = get_coordinates_combinates(coordinates_list, 4)

        right_triangles = get_right_triangle(triple_of_coordinates)
        planar_rectangles = get_planar_rectangle(quadruples_points)

        n_list.append(n)
        triangles_list.append(len(right_triangles))
        forecast_list.append(len(coordinates_list) // 3)

        print(f"{n:>3} | {len(coordinates_list):<6} | {len(right_triangles):<24} | {len(planar_rectangles):<14}")

    if show_graph:
        graph(n_list=n_list, triangles_list=triangles_list, forecast_list=forecast_list)


if __name__ == "__main__":
    doctest.testmod()

    while True:
        choose_mode = input("Обріть режим (а, б, в, пустий рядок - вихід): ")

        if choose_mode.lower() == "а":
            input_placeholder_a = "Введіть точки у тривимірному просторі (у форматі 'X1 Y1 Z1, X2 Y2 Z2, X3 Y3 Z3'): "
            coordinates_input_mode_a = input(input_placeholder_a).strip()
            mode_a(coordinates_input_mode_a)
        elif choose_mode.lower() == "б":
            input_placeholder_b = "Введіть точки у тривимірному просторі (у форматі 'n1 n2 m1 m2' n2 > n1 і m2 > m1): "
            coordinates_input_mode_b = input(input_placeholder_b).strip()
            mode_b(coordinates_input_mode_b)
        elif choose_mode.lower() == "в":
            input_placeholder_с = "Введіть N (натуральне число): "
            coordinates_input_mode_с = int(input(input_placeholder_с).strip())
            mode_c(coordinates_input_mode_с)
        else:
            break

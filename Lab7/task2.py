import math
from itertools import combinations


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


def calculate_distance(cor1, cor2, without_sqrt=False) -> float:
    """Calculate the distance between two points"""
    distance = (cor1[0] - cor2[0]) ** 2 + (cor1[1] - cor2[1]) ** 2 + (cor1[2] - cor2[2]) ** 2
    if without_sqrt is False:
        distance = math.sqrt(distance)
    return float(f"{distance:.2f}")


def get_coordinates_combinates(coordinates: list[tuple[int, int, int]] | None, count) -> list[tuple] | None:
    if coordinates is None:
        return None
    return list(combinations(coordinates, count))


def get_max_distance(coordinate_pairs: list[tuple]) -> tuple[float, tuple[tuple, tuple]]:
    """Calculate the max distance between two points"""
    distance_list = []
    for cor1, cor2 in coordinate_pairs:
        distance = calculate_distance(cor1, cor2)
        distance_list.append((distance, (cor1, cor2)))
    return max(distance_list)


def is_collinear(cor1: tuple, cor2: tuple, cor3: tuple) -> bool: #ЗРОБИТИ ЦИКЛ
    """Check if three points are collinear"""
    v1_x = cor2[0] - cor1[0]
    v1_y = cor2[1] - cor1[1]
    v1_z = cor2[2] - cor1[2]

    v2_x = cor3[0] - cor1[0]
    v2_y = cor3[1] - cor1[1]
    v2_z = cor3[2] - cor1[2]

    return (
        v1_x * v2_y == v1_y * v2_x
        and v1_y * v2_z == v1_z * v2_y
        and v1_x * v2_z == v1_z * v2_x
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


def cross_product(vector1, vector2):
    return (vector1[1] * vector2[2] - vector1[2] * vector2[1],
            vector1[2] * vector2[0] - vector1[0] * vector2[2],
            vector1[0] * vector2[1] - vector1[1] * vector2[0])


def scalar_product(cross_product, vector3):
    return (cross_product[0] * vector3[0] + cross_product[1] * vector3[1] + cross_product[2] * vector3[2])


def scalar_triple_product(vector1, vector2, vector3):
    return scalar_product(cross_product(vector1, vector2), vector3)


def get_planar_rectangle(coordinate_triples: list[tuple, tuple, tuple, tuple] | None):
    planar_rectangles_cor = []
    area = 0
    perimeter = 0
    for cor1, cor2, cor3, cor4 in coordinate_triples:
        ab = (cor2[0] - cor1[0], cor2[1] - cor1[1], cor2[2] - cor1[2])
        ac = (cor3[0] - cor1[0], cor3[1] - cor1[1], cor3[2] - cor1[2])
        ad = (cor4[0] - cor1[0], cor4[1] - cor1[1], cor4[2] - cor1[2])
        cb = (cor2[0] - cor3[0], cor2[1] - cor3[1], cor2[2] - cor3[2])

        distance_ab = calculate_distance(cor1, cor2)
        distance_ac = calculate_distance(cor2, cor3)

        scalar = scalar_triple_product(ab, ac, ad)
        if scalar == 0 and ad == cb:
            area, perimeter = get_area_and_perimeter_of_rectangle(distance_ab, distance_ac)

            planar_rectangles_cor.append((cor1, cor2, cor3, cor4))

    return planar_rectangles_cor, area, perimeter

def get_area_and_perimeter_of_rectangle(ab, ac):
    return ab*ac, 2*(ab + ac)


def mode_a(coordinates: list[tuple]):
    pairs_of_coordinates = get_coordinates_combinates(coordinates, 2)
    triple_of_coordinates = get_coordinates_combinates(coordinates, 3)
    quadruples_points = get_coordinates_combinates(coordinates, 4)

    if ((pairs_of_coordinates is not None) and
            (triple_of_coordinates is not None) and
            (quadruples_points is not None)):
        max_distance = get_max_distance(pairs_of_coordinates)

        count_degenerate_triple = get_count_degenerate_triples(triple_of_coordinates)

        right_triangles = get_right_triangle(triple_of_coordinates)

        planar_rectangle, area, perimeter = get_planar_rectangle(quadruples_points)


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
        if len(planar_rectangle) == 0:
            print("прямокутників немає;")
        else:
            print(f"к-сть плоских прямокуників: {len(planar_rectangle)} з площею {area} та периметром {perimeter};")


def mode_b():
    pass


def mode_c():
    pass

input_placeholder = "Введіть точки у тривимірному просторі (у форматі 'X1 Y1 Z1, X2 Y2 Z2, X3 Y3 Z3'): "
coordinates = split_points(input(input_placeholder).strip())
mode_a(coordinates)

#1 4 -2, 7 7 -2, 3 3 0, 5 8 -4, 4 2 2, 9 6 0
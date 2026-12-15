import doctest


def parse_quadratic(equation):
    """
    Розбирає рядок квадратного рівняння на коефіцієнти (a, b, c).

    >>> parse_quadratic("2x**2 + 5x - 3 = 0")
    (2, 5, -3)
    >>> parse_quadratic("-x**2 - x + 6 = 0")
    (-1, -1, 6)
    >>> parse_quadratic("x**2 - 9 = 0")
    (1, 0, -9)
    >>> parse_quadratic("4x**2 + 8x = 0")
    (4, 8, 0)
    """
    char_checker(equation)
    left_side = equation.replace(" ", "").split("=")[0]
    terms = [t for t in left_side.replace("-", "+-").split("+") if t]

    a = b = c = 0
    for term in terms:
        if term.endswith("x**2"):
            coeff = term[:-4].rstrip("*")
            a += 1 if coeff in ("", "+") else (-1 if coeff == "-" else int(coeff))
        elif term.endswith("x"):
            coeff = term[:-1].rstrip("*")
            b += 1 if coeff in ("", "+") else (-1 if coeff == "-" else int(coeff))
        else:
            c += int(term)

    return a, b, c


def char_checker(equation):
    """
    Перевіряє, чи містить рівняння лише допустимі символи.

    >>> char_checker("2x**2 + 5x - 3 = 0")
    True
    >>> char_checker("x**2 - 4x + 4 = 0")
    True
    >>> char_checker("2y**2 + 5y - 3 = 0")
    Traceback (most recent call last):
        ...
    ValueError: Ваше квадратне рівняння містить НЕДОПУСТИМІ символи!
    """
    for char in equation:
        if not (char.isdigit() or char in ['x', "+", "-", "*", "/", "=", " "]):
            raise ValueError("Ваше квадратне рівняння містить НЕДОПУСТИМІ символи!")
    return True


def solve_quadratic(equation: str) -> tuple[float | None, float | None]:
    """
    Знаходить дійсні корені квадратного рівняння у порядку зростання.

    >>> solve_quadratic("x**2 - 5x + 6 = 0")
    (2.0, 3.0)
    >>> solve_quadratic("x**2 - 4x + 4 = 0")
    (2.0, None)
    >>> solve_quadratic("x**2 + 2x + 5 = 0")
    (None, None)
    >>> solve_quadratic("0x**2 + 2x + 5 = 0")
    Traceback (most recent call last):
        ...
    ValueError: Коефіцієнт біля x**2 НЕ може бути НУЛЕМ!
    """
    char_checker(equation)
    a, b, c = parse_quadratic(equation)

    if a == 0:
        raise ValueError("Коефіцієнт біля x**2 НЕ може бути НУЛЕМ!")

    d = discriminant(equation)

    if d > 0:
        x1 = (-b + d ** 0.5) / (2 * a)
        x2 = (-b - d ** 0.5) / (2 * a)
        return min(x1, x2), max(x1, x2)
    elif d == 0:
        x1 = -b / (2 * a)
        return round(x1, 3), None
    else:
        return None, None


def discriminant(equation):
    """
    Обчислює значення дискримінанта D квадратного рівняння.

    >>> discriminant("x**2 - 5x + 6 = 0")
    1
    >>> discriminant("x**2 - 4x + 4 = 0")
    0
    >>> discriminant("x**2 + 2x + 5 = 0")
    -16
    """
    a, b, c = parse_quadratic(equation)
    return b ** 2 - 4 * a * c


def describe_roots(equation):
    """
    Повертає словесний опис коренів квадратного рівняння.

    >>> describe_roots("x**2 - 5x + 6 = 0")
    'Два різні дійсні корені'
    >>> describe_roots("x**2 - 4x + 4 = 0")
    'Один дійсний (кратний) корінь'
    >>> describe_roots("x**2 + 2x + 5 = 0")
    'Дійсних коренів немає'
    """
    x1, x2 = solve_quadratic(equation)
    if x1 is None:
        return "Дійсних коренів немає"
    elif x2 is None:
        return "Один дійсний (кратний) корінь"
    else:
        return "Два різні дійсні корені"


def vertex(equation):
    """
    Повертає координати вершини параболи (x0, y0), округлені до тисячних.

    >>> vertex("x**2 - 4x + 3 = 0")
    (2.0, -1.0)
    >>> vertex("-2x**2 + 4x + 1 = 0")
    (1.0, 3.0)
    >>> vertex("3x**2 + 2x - 1 = 0")
    (-0.333, -1.333)
    """
    a, b, c = parse_quadratic(equation)
    x0 = -b / (2 * a)
    y0 = a * x0 ** 2 + b * x0 + c
    return round(x0, 3), round(y0, 3)


def verify_root(equation, root):
    """
    Перевіряє, чи є root коренем рівняння з допуском 10^-6.

    >>> verify_root("x**2 - 5x + 6 = 0", 2.0)
    True
    >>> verify_root("x**2 - 5x + 6 = 0", 4.0)
    False
    >>> verify_root("x**2 + 2x + 5 = 0", None)
    False
    """
    if root is None:
        return False
    a, b, c = parse_quadratic(equation)
    return abs(a * root ** 2 + b * root + c) < 1e-6


if __name__ == '__main__':
    doctest.testmod()
    quadratic = input('Введіть квадратне рівняння: ')
    try:
        x1, x2 = solve_quadratic(quadratic)
        vertices_of_parabola = vertex(quadratic)
        description = describe_roots(quadratic)
        is_verify_x1 = verify_root(quadratic, x1)
        is_verify_x2 = verify_root(quadratic, x2)
    except ValueError as e:
        print(e)
    else:
        if x1 is None:
            print("")
        elif x2 is None:
            print(f"x1 = {x1:.3f}")
        else:
            print(f"x1 = {x1:.3f}; x2 = {x2:.3f}")

        print(vertices_of_parabola)
        print(description)
        print(is_verify_x1, is_verify_x2)

import doctest


def char_runs(text: str) -> list | list[tuple]:
    """
    >>> char_runs("aaabccdddd")
    [('a', 3), ('b', 1), ('c', 2), ('d', 4)]
    >>> char_runs("aabbbcccc")
    [('a', 2), ('b', 3), ('c', 4)]
    >>> char_runs("ZZZXXCVVBN")
    [('Z', 3), ('X', 2), ('C', 1), ('V', 2), ('B', 1), ('N', 1)]
    >>> char_runs("RROOOUUNDD")
    [('R', 2), ('O', 3), ('U', 2), ('N', 1), ('D', 2)]
    >>> char_runs("")
    []
    """
    if text == "":
        return []

    result = []
    count = 1
    current_char = text[0]

    for char in text[1:]:
        if current_char == char:
            count += 1
        else:
            result.append((current_char, count))
            count = 1
            current_char = char

    result.append((current_char, count))
    return result


def longest_run(text: list[tuple]) -> list[tuple]:
    """
    >>> char_runs("aaabccdddd")
    [('a', 3), ('b', 1), ('c', 2), ('d', 4)]
    >>> char_runs("aabbbcccc")
    [('a', 2), ('b', 3), ('c', 4)]
    >>> char_runs("ZZZXXCVVBN")
    [('Z', 3), ('X', 2), ('C', 1), ('V', 2), ('B', 1), ('N', 1)]
    >>> char_runs("RROOOUUNDD")
    [('R', 2), ('O', 3), ('U', 2), ('N', 1), ('D', 2)]
    >>> char_runs("")
    []
    """

    if text == []:
        return []

    return text[0]


def rle_encode(text: str) -> str:
    """
    >>> rle_encode("aaabccdddd")
    'a3b1c2d4'
    >>> rle_encode("aabbbcccc")
    'a2b3c4'
    >>> rle_encode("ZZZXXCVVBN")
    'Z3X2C1V2B1N1'
    >>> rle_encode("RROOOUUNDD")
    'R2O3U2N1D2'
    >>> rle_encode("")
    ''
    """
    if text == "":
        return ""

    char_count_list = char_runs(text)
    result_rle_string = ""

    for el in char_count_list:
        result_rle_string += f"{el[0]}{el[1]}"

    return result_rle_string


def is_compressed(rle: str, seq_string: str) -> bool:
    """
    >>> is_compressed("a3b1c2d4", "aaabccdddd")
    True
    >>> is_compressed("a2b3c4", "aabbbcccc")
    True
    >>> is_compressed("Z3X2C1V2B1N1", "ZZZXXCVVBN")
    False
    >>> is_compressed("R2O3U2N1D2", "RROOOUUNDD")
    False
    >>> is_compressed("", "")
    False
    """

    if len(rle) < len(seq_string):
        return True
    return False


if __name__ == '__main__':
    doctest.testmod()

    seq = input("Введіть послідовність: ")

    char_count_list = sorted(char_runs(seq), key=lambda i: i[1], reverse=True)
    print(char_count_list)

    longest_seq = longest_run(char_count_list)
    print(longest_seq)

    encoded_seq = rle_encode(seq)
    print(encoded_seq)

    print(is_compressed(encoded_seq, seq))

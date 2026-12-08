import doctest


def check_n(n: int) -> bool:
    return n > 0


def create_odd_numbers_list(n: int) -> list:
    return [i for i in range(1, n, 2)]


def get_lucky_numbers(odd_numbers_list: list[int]) -> list[int]:
    i = 1
    while i < len(odd_numbers_list):
        step = odd_numbers_list[i]
        if step > len(odd_numbers_list):
            break
        del odd_numbers_list[step-1 :: step]
        i += 1
    return odd_numbers_list

def amazing_output(lst: list[int], n: int) -> None:
    formatted_text = ""
    counter = 0

    for el in lst:
        space_len = len(str(n)) - len(str(el))
        formatted_text += " " * space_len + str(el)
        formatted_text += "  "
        counter += 1
        if counter % 5 == 0:
                formatted_text += "\n\n"

    print(formatted_text)


N = int(input("Введіть бажану довжину списка: "))

if check_n(N):
    unlucky_list = create_odd_numbers_list(N)
    lucky_lst = get_lucky_numbers(unlucky_list)
    amazing_output(lucky_lst, N)

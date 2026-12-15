import doctest


def analyze_email(address: str) -> dict:
    single_snail = 0
    dot = 0
    two_letters_after_last_dot = False

    for letter in address:
        if letter == '@':
            single_snail += 1
        elif letter == '.':
            dot += 1

    if len(address.split(".")[-1]) >= 2:
        two_letters_after_last_dot = True

    address_word_begins_letter = all(
        bool(word) and word[0].isalpha()
        for part in address.split("@")
        for word in part.split(".")
    )

    letters = 0
    uppercase = 0
    digits = 0
    special = 0

    for char in address:
        if char.isalpha():
            letters += 1
            if char.isupper():
                uppercase += 1
        elif char.isdigit():
            digits += 1
        else:
            special += 1

    return {"single_snail": single_snail,
            "dot": dot,
            "two_letters_after_last_dot": two_letters_after_last_dot,
            "address_word_begins_letter": address_word_begins_letter,
            "letters": letters,
            "uppercase": uppercase,
            "digits": digits,
            "special": special}


def check_email(address: str) -> int:
    """
    Перевіряє коректність та рівень захищеності електронної пошти.
    Повертає -1 для некоректної адреси, 0 для коректної та 1 для захищеної.

    >>> check_email("8italiy.com")
    -1
    >>> check_email("vitaliy..pakl@2008gmail.com")
    -1
    >>> check_email("")
    -1
    >>> check_email("VitaliyPakl2008gmail.com")
    -1
    >>> check_email("VitaliyPakl2008@@gmail.com")
    -1
    >>> check_email("vitaliy.pakl@gmail")
    -1
    >>> check_email("Vitaliy.pakl@gmail")
    -1
    >>> check_email("vitaliy@gmail.com")
    0
    >>> check_email("vp@gmail.com")
    0
    >>> check_email("VitaliyPakl2008@gmail.com")
    1
    """
    analyze_email_result = analyze_email(address)
    single_snail = analyze_email_result["single_snail"]
    dot = analyze_email_result["dot"]
    two_letters_after_last_dot = analyze_email_result["two_letters_after_last_dot"]
    address_word_begins_letter = analyze_email_result["address_word_begins_letter"]
    letters = analyze_email_result["letters"]
    uppercase = analyze_email_result["uppercase"]
    digits = analyze_email_result["digits"]
    special = analyze_email_result["special"]

    if (single_snail == 1
            and 1 <= dot <= 2
            and two_letters_after_last_dot
            and address_word_begins_letter
            and '.' in address.split('@')[-1]):
        if (len(address) >= 10
                and letters >= 5
                and uppercase >= 1
                and 2 * uppercase <= letters
                and digits >= 1
                and special >= 1):
            return 1
        return 0
    else:
        return -1


def mask_email(address: str) -> str:
    """
    Маскує символи захищеної email-адреси, залишаючи перші літери слів та доменну зону.
    >>> mask_email("VitaliyPakl2008@gmail.com")
    'V**************@g****.com'
    >>> mask_email("Aww11sfjdiW.djd@gmail.com")
    'A**********.d**@g****.com'
    """
    result = ""

    is_first = True

    address_reverse = address[::-1]
    domen_zone_position = address_reverse.find(".")
    domen_zone = address_reverse[:domen_zone_position][::-1]
    address = address_reverse[domen_zone_position:][::-1]

    for char in address:
        if is_first:
            result += char
            is_first = False
        else:
            if char == "." or char == "@":
                result += char
                is_first = True
            else:
                result += "*"
    return result + domen_zone


def protection_problems(address: str) -> str:
    r"""
    Повертає рядок із переліком порушених вимог коректності та захищеності email-адреси.
    Якщо адреса захищена, повертає порожній рядок.

    >>> protection_problems("VitaliyPakl2008@gmail.com")
    ''
    >>> protection_problems("Vitaliy.pak1l@gmail.com.ua")
    'Адреса має містити 1 або 2 крапки\n'
    >>> protection_problems("vitaliy@gmail.com")
    'Адреса повинна містити хоча б одну велику букву\nАдреса повинна містити хоча б одну цифру\n'
    >>> protection_problems("8it@a.c")
    'Ваша адреса не містить двох букв після останньої крапки\nУ вас кожне слово НЕ починається з букви\nДовжина адреси має бути не менше 10 символів\nАдреса повинна містити принаймні 5 букв\nАдреса повинна містити хоча б одну велику букву\n'
    """

    result = ""
    if check_email(address) == 1:
        return result

    analyze_email_result = analyze_email(address)
    single_snail = analyze_email_result["single_snail"]
    dot = analyze_email_result["dot"]
    two_letters_after_last_dot = analyze_email_result["two_letters_after_last_dot"]
    address_word_begins_letter = analyze_email_result["address_word_begins_letter"]
    letters = analyze_email_result["letters"]
    uppercase = analyze_email_result["uppercase"]
    digits = analyze_email_result["digits"]
    special = analyze_email_result["special"]

    if single_snail != 1:
        result += "Адреса має містити рівно один символ '@'\n"
    if not (1 <= dot <= 2) or '.' not in address.split('@')[-1]:
        result += "Адреса має містити 1 або 2 крапки\n"
    if not two_letters_after_last_dot:
        result += "Ваша адреса не містить двох букв після останньої крапки\n"
    if not address_word_begins_letter:
        result += "У вас кожне слово НЕ починається з букви\n"
    if len(address) < 10:
        result += "Довжина адреси має бути не менше 10 символів\n"
    if letters < 5:
        result += "Адреса повинна містити принаймні 5 букв\n"
    if uppercase < 1:
        result += "Адреса повинна містити хоча б одну велику букву\n"
    if 2 * uppercase > letters:
        result += "Великих букв не може бути більше, ніж половина всіх букв\n"
    if digits < 1:
        result += "Адреса повинна містити хоча б одну цифру\n"
    if special < 1:
        result += "Адреса повинна містити хоча б один спецсимвол (не букву і не цифру)\n"

    return result


if __name__ == '__main__':
    doctest.testmod()

    email = input("Введіть email: ").strip()

    try:
        checked_email = check_email(email)
        if checked_email != 1:
            raise ValueError(f"Недостатній рівень захисту. У вас {checked_email}, a має бути 1")
        else:
            print(checked_email)
    except ValueError as e:
        print(e)
    else:
        masked_email = mask_email(email)
        print(masked_email)
    finally:
        list_of_protection_problems = protection_problems(email)
        print(list_of_protection_problems)

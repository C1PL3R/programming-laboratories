def check_email(address: str) -> int:
    single_snail = False
    dot = 0
    two_letters_after_last_dot = False

    for letter in address:
        if letter == '@':
            single_snail = True
        elif letter == '.':
            dot += 1

    if len(address.split(".")[-1]) >= 2:
        two_letters_after_last_dot = True

    address_word_begins_letter = all(
        word[0].isalpha() for part in address.split("@") for word in part.split(".")
    )

    adress_length = len(address) >= 10

    if single_snail and dot <= 2 and two_letters_after_last_dot and address_word_begins_letter: return 0
    else: return -1


if __name__ == '__main__':
    email = input("Введіть email: ").strip()

    result = check_email(email)

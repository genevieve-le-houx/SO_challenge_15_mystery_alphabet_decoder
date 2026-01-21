from typing import List, Tuple


def words_from_file(filepath):
    with open(filepath, "r", encoding="utf-8") as file:
        content = file.read()

    return content.split("\n")

def get_every_letters(list_words: List[str]) -> List[str]:
    list_letters = []

    # The most plausible order is by first letter of words
    for word in list_words:
        if (letter := word[0]) not in list_letters:
            list_letters.append(letter)

    # Add the other letters
    for word in list_words:
        for letter in word:
            if letter not in list_letters:
                list_letters.append(letter)

    return list_letters


def order_letters(list_words) -> Tuple[List[str], int]:
    possible_list = get_every_letters(list_words)

    done_sorting = False
    iteration = 0
    while not done_sorting:
        changed_anything = False
        for i, word in enumerate(list_words):
            if i == 0:
                continue

            word_prec = list_words[i - 1]

            j = 0
            letter_prec, letter = word_prec[j], word[j]

            while letter_prec == letter:
                j += 1
                letter_prec, letter = word_prec[j], word[j]

            # Different letter, order them correctly
            index_letter = possible_list.index(letter)
            index_letter_prec = possible_list.index(letter_prec)

            if index_letter_prec > index_letter:
                possible_list.remove(letter_prec)
                possible_list.insert(index_letter, letter_prec)
                changed_anything = True

        if not changed_anything:
            done_sorting = True

        iteration += 1

    return possible_list, iteration


def validate_order(list_words: List[str], possible_list: List[str]) -> bool:
    for i, word in enumerate(list_words):
        if i == 0:
            continue

        word_prec = list_words[i - 1]

        j = 0
        letter_prec, letter = word_prec[j], word[j]

        while letter_prec == letter:
            j += 1
            letter_prec, letter = word_prec[j], word[j]

        # Different letter, order them correctly
        index_letter = possible_list.index(letter)
        index_letter_prec = possible_list.index(letter_prec)

        if index_letter_prec > index_letter:
            return False

    return True


def main():
    list_words = words_from_file("words.txt")
    list_possibilities, iteration = order_letters(list_words)
    print(f"Found order in {iteration} iterations")
    print("".join(list_possibilities))

    if validate_order(list_words, list_possibilities):
        print("Valid order")
    else:
        print("Invalid order")


if __name__ == "__main__":
    main()

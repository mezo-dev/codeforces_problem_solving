


def reverse_word(s: str) -> str:
    word = ""
    for ch in s.split():
        word += ch[::-1] + " "

    return word[:-1]


s = input()
print(reverse_word(s))
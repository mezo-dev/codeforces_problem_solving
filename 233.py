


def reverse_word(s: str) -> str:

    return " ".join(ch[::-1] for ch in s.split())

s = input()
print(reverse_word(s))
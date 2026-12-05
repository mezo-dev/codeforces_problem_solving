


def too_long_word(word: str) -> str:

    def is_too_long(word):
        return len(word) > 10
    
    new_str = ""

    if is_too_long(word):

        new_str = word[0] + f"{len(word) - 2}" + word[-1]
    else:
        return word
    
    return new_str



t = int(input())
for _ in range(t):
    s = input()
    print(too_long_word(s))




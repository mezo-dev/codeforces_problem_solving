def new_words(s: str) -> int:
    letters = {
        "e": 0,
        "g": 0,
        "y": 0,
        "p": 0,
        "t": 0
    }

    for ch in s:
        if ch in letters:
            letters[ch] += 1

    return min(letters.values())


s = input().strip().lower()
print(new_words(s))

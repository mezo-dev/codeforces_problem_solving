
def count_letters(s: str) -> dict:

    counts = {}

    for ch in s:
        counts[ch] = counts.get(ch, 0) + 1
    return counts


s = input()
for ch, n in sorted(count_letters(s).items()):
    print(f"{ch} : {n}")
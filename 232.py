


def subsequence_string(s: str) -> str:
    target = "hello"
    j = 0

    for ch in s:
        if j < len(target) and ch == target[j]:
            j+=1
    return "YES" if j == len(target) else "NO"

s = input()
print(subsequence_string(s))
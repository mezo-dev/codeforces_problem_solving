



def comparison(s: str) -> str:
    right = ""
    left = ""

    for i in range(len(s) - 1):
        left = s[:i]
        right = s[i:]

        sorted(left)
        sorted(right)

    return left+right

s = input()
print(comparison(s))

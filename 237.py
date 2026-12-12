



def comparison(s: str) -> str:
    answer = s

    for i in range(1, len(s)):
        left = s[:i]
        right = s[i:]

        left = ''.join(sorted(left))
        right = ''.join(sorted(right))
    
        candidate = left + right

        if candidate < answer:
            answer = candidate

    return answer

s = input()
print(comparison(s))

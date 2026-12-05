



def good_or_bad(s: str) -> str:
    for i in range(len(s)):
        if s[i:i+3] == "010" or s[i:i] == "101":
            return "Good"
    return "Bad"

t = int(input())
for _ in range(t):
    s = input()
    print(good_or_bad(s))
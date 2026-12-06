

def love_str(s: str, t: str) -> str:
    new_str = ""

    m = min(len(s), len(t))

    for i in range(m):
        new_str += s[i]
        new_str += t[i]
    new_str += s[m:] + t[m:]
    return new_str

n = int(input())
for _ in range(n):
    s, t = map(str, input().split())
    print(love_str(s,t))
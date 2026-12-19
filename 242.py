



def stair_or_peak(a: int, b: int, c: int) -> str:
    if a < b < c:
        return "STAIR"
    
    elif a < b > c:
        return "PEAK"
    
    return "NONE"

t = int(input())
for _ in range(t):
    a, b, c = map(int, input().split())
    print(stair_or_peak(a, b, c))

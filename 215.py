



# def range_sum(l: int, r: int) -> int:
#     total = 0
#     for i in range(l, r + 1):
#         total += i
#     return total



def range_sum(l: int, r: int) -> int:
    l, r = min(l, r), max(l, r)

    return (r - l + 1) * (l + r) // 2


t = int(input())

for _ in range(t):
    l, r = map(int, input().split())
    print(range_sum(l, r))
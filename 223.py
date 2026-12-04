
def even_hate_odd(arr: list[int], n: int):

    def is_even(num: int) -> bool:
        return num % 2 == 0
    
    even_count = 0
    odd_count = 0
    for num in arr:
        if is_even(num):
            even_count += 1
        else:
            odd_count += 1
    
    if not is_even(n):
        print(-1)

    elif even_count == odd_count:
        print(0)

    else:
        print(abs(even_count - odd_count) // 2)


t = int(input())
for _ in range(t):
    n = int(input())
    arr = list(map(int, input().split()))
    even_hate_odd(arr, n)
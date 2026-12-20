



def avaliable_place(n: int) -> int:
    count = 0

    for _ in range(n):
        p, q = map(int, input().split())

        if q - p >= 2:
            count += 1

    return count

n = int(input().strip())
print(avaliable_place( n))
def exam(n: int) -> int:

    if n == 0:
        return 1

    cycle = [6, 8, 4, 2]  
    return cycle[n % 4]


n = int(input())
print(exam(n))

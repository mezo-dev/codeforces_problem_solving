def print_even_numbers(a: int, b: int) -> None:
    start, end = min(a, b), max(a, b)

    if start % 2 != 0:
        start += 1

    for n in range(start, end + 1, 2):
        print(n)


a, b = map(int, input().split())
print_even_numbers(a, b)

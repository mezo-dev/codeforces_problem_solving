

def summation_of_odd(a: int, b: int) -> int:
    first, last = min(a, b), max(a, b)

    if first % 2 == 0:
        first+=1
    if last % 2 == 0:
        last -= 1
    
    n = (last - first) // 2 + 1
    sum_of_odd = n * (first + last) // 2
    return sum_of_odd
    
def summation_of_evens(a: int, b: int) -> int:
    first, last = min(a, b), max(a , b)

    if first % 2 != 0:
        first += 1

    if last % 2 != 0:
        last -= 1

    n = (last - first) // 2 + 1
    sum_of_evens = n * (first + last) // 2
    return sum_of_evens

def sum_of_range(a: int, b: int) -> str:
    sum_of_numbers = (abs(b - a) + 1) * (a + b) // 2

    sum_of_evens = summation_of_evens(a, b)

    sum_of_odds = summation_of_odd(a, b)

    print(f"{sum_of_numbers}\n{sum_of_evens}\n{sum_of_odds}")



a, b = map(int, input().split())
sum_of_range(a, b)